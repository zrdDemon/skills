#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jenkins 构建工具 - zrdJenk 技能引用文件
用于触发 Jenkins 项目的构建任务
"""

import sys
import time
from typing import Optional, Dict, Any
import requests


class JenkinsBuildTool:
    """Jenkins 构建工具类"""

    def __init__(self, jenkins_url: str, username: str, token: str):
        """
        初始化 Jenkins 构建工具

        Args:
            jenkins_url: Jenkins 服务器地址，如 http://192.168.0.26:10240/
            username: Jenkins 用户名
            token: Jenkins API Token
        """
        self.jenkins_url = jenkins_url.rstrip('/')
        self.username = username
        self.token = token
        self.auth = (username, token)
        self.session = requests.Session()
        self.session.auth = self.auth

    def build_with_parameters(
        self,
        job_path: str,
        branch: str,
        parameters: Optional[Dict[str, str]] = None,
        delay_sec: int = 0
    ) -> Dict[str, Any]:
        """
        触发带参数的 Jenkins 构建

        Args:
            job_path: 任务路径，如 job/hj-admin
            branch: 分支名，如 dev
            parameters: 其他构建参数
            delay_sec: 延迟秒数

        Returns:
            包含构建结果的字典
        """
        # 构建基础参数
        build_params = {
            'BRANCH': branch
        }

        # 合并额外参数
        if parameters:
            build_params.update(parameters)

        # 构建请求 URL
        job_url = f"{self.jenkins_url}/{job_path}/buildWithParameters"
        if delay_sec > 0:
            job_url = f"{self.jenkins_url}/{job_path}/buildWithParameters?delay={delay_sec}sec"

        try:
            print(f"正在触发 Jenkins 构建...")
            print(f"  Jenkins 地址: {self.jenkins_url}")
            print(f"  任务路径: {job_path}")
            print(f"  分支: {branch}")
            print(f"  构建参数: {build_params}")

            # 发送构建请求
            response = self.session.post(
                job_url,
                data=build_params,
                headers={'Content-Type': 'application/x-www-form-urlencoded'}
            )

            if response.status_code in [200, 201]:
                print(f"✓ 构建触发成功！")
                # 获取队列位置（如果响应头中有）
                queue_url = response.headers.get('Location', '')
                return {
                    'success': True,
                    'status_code': response.status_code,
                    'queue_url': queue_url,
                    'message': '构建已触发'
                }
            else:
                print(f"✗ 构建触发失败！")
                print(f"  状态码: {response.status_code}")
                print(f"  响应: {response.text}")
                return {
                    'success': False,
                    'status_code': response.status_code,
                    'error': response.text
                }

        except requests.exceptions.RequestException as e:
            print(f"✗ 网络请求异常: {e}")
            return {
                'success': False,
                'error': str(e)
            }

    def get_build_status(self, job_path: str, build_number: int) -> Dict[str, Any]:
        """
        获取构建状态

        Args:
            job_path: 任务路径
            build_number: 构建号

        Returns:
            构建状态信息
        """
        try:
            api_url = f"{self.jenkins_url}/{job_path}/{build_number}/api/json"
            response = self.session.get(api_url)

            if response.status_code == 200:
                build_info = response.json()
                return {
                    'success': True,
                    'building': build_info.get('building', False),
                    'result': build_info.get('result'),
                    'url': build_info.get('url'),
                    'timestamp': build_info.get('timestamp')
                }
            else:
                return {
                    'success': False,
                    'error': f"获取构建状态失败: {response.status_code}"
                }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

    def get_last_build_number(self, job_path: str) -> Optional[int]:
        """
        获取最后一次构建号

        Args:
            job_path: 任务路径

        Returns:
            构建号，失败返回 None
        """
        try:
            api_url = f"{self.jenkins_url}/{job_path}/api/json"
            response = self.session.get(api_url)

            if response.status_code == 200:
                job_info = response.json()
                last_build = job_info.get('lastBuild', {})
                return last_build.get('number')
            return None
        except Exception as e:
            print(f"获取构建号失败: {e}")
            return None

    def wait_for_build_completion(
        self,
        job_path: str,
        build_number: int,
        timeout: int = 1800,
        poll_interval: int = 10
    ) -> Dict[str, Any]:
        """
        等待构建完成

        Args:
            job_path: 任务路径
            build_number: 构建号
            timeout: 超时时间（秒）
            poll_interval: 轮询间隔（秒）

        Returns:
            构建结果
        """
        start_time = time.time()

        print(f"等待构建完成（构建号: {build_number}）...")

        while time.time() - start_time < timeout:
            status = self.get_build_status(job_path, build_number)

            if not status['success']:
                print(f"获取构建状态失败: {status.get('error')}")
                time.sleep(poll_interval)
                continue

            if not status['building']:
                result = status.get('result')
                if result == 'SUCCESS':
                    print(f"✓ 构建成功！")
                    return {'success': True, 'result': 'SUCCESS'}
                elif result == 'FAILURE':
                    print(f"✗ 构建失败！")
                    return {'success': False, 'result': 'FAILURE'}
                elif result == 'ABORTED':
                    print(f"✗ 构建已中止！")
                    return {'success': False, 'result': 'ABORTED'}
                else:
                    print(f"构建状态: {result}")
                    return {'success': False, 'result': result}

            elapsed = int(time.time() - start_time)
            print(f"  构建中... 已等待 {elapsed} 秒")
            time.sleep(poll_interval)

        print(f"✗ 等待超时（{timeout}秒）")
        return {'success': False, 'error': 'timeout'}


# hj-admin 项目配置
HJ_ADMIN_CONFIG = {
    'job_path': 'job/hj-admin',
    'default_branch': 'dev',
    'jenkins_url': 'http://192.168.0.26:10240/',
    'username': 'zrd',
}


def build_hj_admin(branch: str = 'dev', wait: bool = False, timeout: int = 1800) -> Dict[str, Any]:
    """
    触发 hj-admin 项目构建

    Args:
        branch: 分支名，默认 dev
        wait: 是否等待构建完成
        timeout: 等待超时时间（秒）

    Returns:
        构建结果字典
    """
    # 需要从环境变量或配置文件获取 token
    token = "11b1a1cba14157f139ce198cecf05190e9"  # 请替换为实际的 API Token

    jenkins = JenkinsBuildTool(
        jenkins_url=HJ_ADMIN_CONFIG['jenkins_url'],
        username=HJ_ADMIN_CONFIG['username'],
        token=token
    )

    # 触发构建
    result = jenkins.build_with_parameters(
        job_path=HJ_ADMIN_CONFIG['job_path'],
        branch=branch,
        delay_sec=0
    )

    if not result['success']:
        return result

    # 获取构建号
    time.sleep(2)  # 等待队列处理
    build_number = jenkins.get_last_build_number(HJ_ADMIN_CONFIG['job_path'])

    if build_number:
        result['build_number'] = build_number
        result['build_url'] = f"{HJ_ADMIN_CONFIG['jenkins_url']}/{HJ_ADMIN_CONFIG['job_path']}/{build_number}"

        # 如果需要等待，等待构建完成
        if wait:
            build_result = jenkins.wait_for_build_completion(
                HJ_ADMIN_CONFIG['job_path'],
                build_number,
                timeout=timeout
            )
            result['build_result'] = build_result

    return result


if __name__ == "__main__":
    # 示例：构建 hj-admin 的 dev 分支
    result = build_hj_admin(branch='dev', wait=False)

    if result['success']:
        print(f"\n构建触发成功！")
        print(f"构建号: #{result.get('build_number', 'N/A')}")
        print(f"构建 URL: {result.get('build_url', 'N/A')}")
    else:
        print(f"\n构建触发失败: {result.get('error')}")
        sys.exit(1)
