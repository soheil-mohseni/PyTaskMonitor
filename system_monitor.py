import psutil
import os

class SystemMonitor:
    """Monitor Os resource"""
    
    @staticmethod
    def get_cpu_usage():
        """Cpu Usage"""
        return psutil.cpu_percent(interval=1)
    
    @staticmethod
    def get_ram_usage():
        """Ram Usage"""
        memory = psutil.virtual_memory()
        return {
            'percent': memory.percent,
            'used_gb': memory.used / (1024**3),
            'total_gb': memory.total / (1024**3)
        }
    
    @staticmethod
    def get_active_processes():
        """Active cpu proccesor list"""
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'cpu': proc.info['cpu_percent'],
                    'memory': proc.info['memory_percent']
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        return sorted(processes, key=lambda x: x['cpu'], reverse=True)[:10]
    
    @staticmethod
    def display_system_info():
        """Show OS Info"""
        cpu = SystemMonitor.get_cpu_usage()
        ram = SystemMonitor.get_ram_usage()
        
        print("\n" + "="*50)
        print("📊 OS status")
        print("="*50)
        print(f"🔴 CPU: {cpu}%")
        print(f"🟢 RAM: {ram['percent']}% ({ram['used_gb']:.2f}/{ram['total_gb']:.2f} GB)")
        print("="*50)
        
        print("\n🔹 10 best core:")
        processes = SystemMonitor.get_active_processes()
        print(f"{'PID':<8} {'name':<30} {'CPU%':<8} {'RAM%':<8}")
        print("-"*60)
        for proc in processes:
            print(f"{proc['pid']:<8} {proc['name']:<30} {proc['cpu']:<8.1f} {proc['memory']:<8.2f}")
