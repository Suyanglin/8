#!/usr/bin/env python3
"""
Web服务器配置脚本
支持自定义端口和目录配置
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path


class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """自定义HTTP请求处理器,添加CORS支持"""
    
    def end_headers(self):
        """添加CORS头部支持跨域访问"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        sys.stdout.write("%s - - [%s] %s\n" %
                        (self.address_string(),
                         self.log_date_time_string(),
                         format % args))


def start_server(port=8080, directory='.'):
    """
    启动Web服务器
    
    Args:
        port: 服务器端口号(默认8080)
        directory: 服务器根目录(默认当前目录)
    """
    try:
        # 切换到指定目录
        if directory != '.':
            if not os.path.exists(directory):
                print(f"错误: 目录 '{directory}' 不存在")
                return False
            os.chdir(directory)
        
        # 创建服务器
        handler = CustomHTTPRequestHandler
        
        with socketserver.TCPServer(("", port), handler) as httpd:
            print("=" * 60)
            print(f"🚀 Web服务器启动成功!")
            print(f"📁 服务目录: {os.getcwd()}")
            print(f"🌐 访问地址: http://localhost:{port}/")
            print(f"📄 主页地址: http://localhost:{port}/index.html")
            print("=" * 60)
            print("按 Ctrl+C 停止服务器")
            print()
            
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\n\n服务器已停止")
                return True
                
    except OSError as e:
        if e.errno == 48 or e.errno == 98:  # Address already in use
            print(f"❌ 错误: 端口 {port} 已被占用")
            print(f"💡 建议: 请尝试其他端口,例如: python3 server_config.py --port {port + 1}")
        elif e.errno == 13:  # Permission denied
            print(f"❌ 错误: 没有权限绑定端口 {port}")
            print(f"💡 建议: 请使用1024以上的端口号")
        else:
            print(f"❌ 错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return False


def main():
    """主函数,处理命令行参数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='启动Web服务器')
    parser.add_argument('--port', '-p', type=int, default=8080,
                       help='服务器端口号(默认: 8080)')
    parser.add_argument('--directory', '-d', type=str, default='.',
                       help='服务器根目录(默认: 当前目录)')
    
    args = parser.parse_args()
    
    # 验证端口号
    if args.port < 1 or args.port > 65535:
        print("❌ 错误: 端口号必须在1-65535之间")
        sys.exit(1)
    
    if args.port < 1024:
        print("⚠️  警告: 使用1024以下的端口可能需要管理员权限")
    
    # 启动服务器
    success = start_server(args.port, args.directory)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
