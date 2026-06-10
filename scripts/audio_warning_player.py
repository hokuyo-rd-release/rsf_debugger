#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import subprocess
import os
from ament_index_python.packages import get_package_share_directory

class AudioWarningPlayer(Node):
    def __init__(self):
        super().__init__('audio_warning_player')
        
        # パラメータの宣言（トピック名などを変更可能にする）
        self.declare_parameter('sub_topic', '/rsf/audio_warning')
        topic_name = self.get_parameter('sub_topic').get_parameter_value().string_value

        self.subscription = self.create_subscription(
            String,
            topic_name,
            self.listener_callback,
            10)
        
        # 音声ファイルが格納されているディレクトリのパスを取得
        self.sound_dir = os.path.join(
            get_package_share_directory('rsf_debugger'),
            'sounds'
        )
        
        self.get_logger().info(f'Audio Warning Player started. Subscribing to: {topic_name}')

    def listener_callback(self, msg):
        # メッセージ内容（例: "cpu_overload"）に基づいた wav ファイルを探す
        sound_file = os.path.join(self.sound_dir, f'{msg.data}.wav')
        
        if os.path.exists(sound_file):
            self.get_logger().info(f'Playing sound: {sound_file}')
            try:
                # aplay を使用して非同期で再生
                subprocess.Popen(['aplay', '-q', sound_file])
            except Exception as e:
                self.get_logger().error(f'Failed to play sound: {e}')
        else:
            self.get_logger().warn(f'Sound file not found: {sound_file}')

def main(args=None):
    rclpy.init(args=args)
    node = AudioWarningPlayer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
