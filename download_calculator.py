import tkinter as tk
from tkinter import ttk
import math

class DownloadCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("下载速度计算器")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # 设置样式
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("微软雅黑", 10))
        self.style.configure("TButton", font=("微软雅黑", 10))
        self.style.configure("TEntry", font=("微软雅黑", 10))
        self.style.configure("TCombobox", font=("微软雅黑", 10))
        
        # 创建主框架
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 文件大小输入
        ttk.Label(main_frame, text="文件大小:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.file_size = ttk.Entry(main_frame, width=15)
        self.file_size.grid(row=0, column=1, sticky=tk.W, pady=5)
        
        # 文件大小单位选择
        self.file_size_unit = ttk.Combobox(main_frame, width=5, state="readonly")
        self.file_size_unit["values"] = ["B", "KB", "MB", "GB", "TB"]
        self.file_size_unit.current(3)  # 默认选择MB
        self.file_size_unit.grid(row=0, column=2, sticky=tk.W, pady=5)
        
        # 网速输入
        ttk.Label(main_frame, text="网速:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.speed = ttk.Entry(main_frame, width=15)
        self.speed.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        # 网速单位选择
        self.speed_unit = ttk.Combobox(main_frame, width=5, state="readonly")
        self.speed_unit["values"] = ["Mbps", "MB/s", "KB/s"]
        self.speed_unit.current(0)  # 默认选择Mbps
        self.speed_unit.grid(row=1, column=2, sticky=tk.W, pady=5)
        
        # 计算按钮
        calculate_btn = ttk.Button(main_frame, text="计算", command=self.calculate)
        calculate_btn.grid(row=2, column=0, columnspan=3, pady=15)
        
        # 结果显示框架
        result_frame = ttk.LabelFrame(main_frame, text="下载时间", padding="10")
        result_frame.grid(row=3, column=0, columnspan=3, sticky=tk.W+tk.E, pady=10)
        
        # 结果显示
        self.result_var = tk.StringVar()
        self.result_var.set("请输入文件大小和网速")
        self.result_label = ttk.Label(result_frame, textvariable=self.result_var, font=("微软雅黑", 10))
        self.result_label.pack(fill=tk.BOTH, expand=True)
        
        # 详细结果显示
        self.detail_var = tk.StringVar()
        self.detail_label = ttk.Label(result_frame, textvariable=self.detail_var, font=("微软雅黑", 9))
        self.detail_label.pack(fill=tk.BOTH, expand=True)
    
    def calculate(self):
        try:
            # 获取文件大小和单位
            file_size = float(self.file_size.get())
            file_unit = self.file_size_unit.get()
            
            # 获取网速和单位
            speed = float(self.speed.get())
            speed_unit = self.speed_unit.get()
            
            # 将文件大小转换为字节
            size_in_bytes = self.convert_to_bytes(file_size, file_unit)
            
            # 将网速转换为字节/秒
            speed_in_bytes = self.convert_speed_to_bytes_per_second(speed, speed_unit)
            
            # 计算下载时间（秒）
            download_time_seconds = size_in_bytes / speed_in_bytes
            
            # 格式化时间显示
            time_str = self.format_time(download_time_seconds)
            
            # 更新结果显示
            self.result_var.set(time_str)
            
            # 显示详细信息
            detail = f"文件大小: {self.format_size(size_in_bytes)}\n"
            detail += f"下载速度: {self.format_speed(speed_in_bytes)}\n"
            detail += f"总计: {download_time_seconds:.2f} 秒"
            self.detail_var.set(detail)
            
        except ValueError:
            self.result_var.set("请输入有效的数字")
            self.detail_var.set("")
    
    def convert_to_bytes(self, size, unit):
        """将不同单位的大小转换为字节"""
        units = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4}
        return size * units[unit]
    
    def convert_speed_to_bytes_per_second(self, speed, unit):
        """将不同单位的速度转换为字节/秒"""
        if unit == "Mbps":
            return speed * 1000 * 1000 / 8  # Mbps转换为B/s (1Mbps = 1,000,000 bits/s = 125,000 B/s)
        elif unit == "MB/s":
            return speed * 1024 * 1024  # MB/s转换为B/s
        elif unit == "KB/s":
            return speed * 1024  # KB/s转换为B/s
        return speed
    
    def format_time(self, seconds):
        """格式化时间显示"""
        if seconds < 60:
            return f"{seconds:.2f} 秒"
        elif seconds < 3600:
            minutes = seconds / 60
            return f"{minutes:.2f} 分钟"
        elif seconds < 86400:
            hours = seconds / 3600
            return f"{hours:.2f} 小时"
        else:
            days = seconds / 86400
            return f"{days:.2f} 天"
    
    def format_size(self, bytes_size):
        """格式化文件大小显示"""
        if bytes_size < 1024:
            return f"{bytes_size:.2f} B"
        elif bytes_size < 1024**2:
            return f"{bytes_size/1024:.2f} KB"
        elif bytes_size < 1024**3:
            return f"{bytes_size/(1024**2):.2f} MB"
        elif bytes_size < 1024**4:
            return f"{bytes_size/(1024**3):.2f} GB"
        else:
            return f"{bytes_size/(1024**4):.2f} TB"
    
    def format_speed(self, bytes_per_second):
        """格式化速度显示"""
        if bytes_per_second < 1024:
            return f"{bytes_per_second:.2f} B/s"
        elif bytes_per_second < 1024**2:
            return f"{bytes_per_second/1024:.2f} KB/s"
        elif bytes_per_second < 1024**3:
            return f"{bytes_per_second/(1024**2):.2f} MB/s"
        else:
            return f"{bytes_per_second/(1024**3):.2f} GB/s"

def main():
    root = tk.Tk()
    app = DownloadCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
