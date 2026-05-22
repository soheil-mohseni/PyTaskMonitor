import threading
import multiprocessing
import time
from utils import find_primes, heavy_computation

# Module-level worker functions for multiprocessing
def _process_worker_primes(start, end, result_queue):
    """Worker function for finding primes in a process"""
    try:
        primes = find_primes(start, end, stop_flag=None)
        result_queue.put(('success', primes))
    except Exception as e:
        result_queue.put(('error', str(e)))

def _process_worker_computation(iterations, result_queue):
    """Worker function for heavy computation in a process"""
    try:
        result = heavy_computation(iterations, stop_flag=None)
        result_queue.put(('success', result))
    except Exception as e:
        result_queue.put(('error', str(e)))

class TaskRunner:
    """Manages task execution using threads and processes"""
    
    def __init__(self):
        # Dictionary to store active threads: {thread_id: (thread_obj, stop_flag, task_name)}
        self.active_threads = {}
        # Dictionary to store active processes: {pid: (process_obj, task_name, result_queue)}
        self.active_processes = {}
        self.thread_counter = 0
        
    def run_with_thread(self, task_type='primes', **kwargs):
        """Run a task using threading"""
        self.thread_counter += 1
        thread_id = self.thread_counter
        stop_flag = threading.Event()
        
        if task_type == 'primes':
            start = kwargs.get('start', 1)
            end = kwargs.get('end', 100000)
            task_name = f"Find Primes ({start}-{end})"
            
            def worker():
                print(f"\n🧵 Thread {thread_id} started: {task_name}")
                start_time = time.time()
                result = find_primes(start, end, stop_flag)
                elapsed = time.time() - start_time
                
                if not stop_flag.is_set():
                    print(f"\n✅ Thread {thread_id} completed in {elapsed:.2f}s")
                    print(f"Found {len(result)} primes")
                    # Remove from active list when completed normally
                    if thread_id in self.active_threads:
                        del self.active_threads[thread_id]
                # If stopped, don't delete here - let stop_thread() handle it
                    
        elif task_type == 'computation':
            iterations = kwargs.get('iterations', 1000000)
            task_name = f"Heavy Computation ({iterations} iterations)"
            
            def worker():
                print(f"\n🧵 Thread {thread_id} started: {task_name}")
                start_time = time.time()
                result = heavy_computation(iterations, stop_flag)
                elapsed = time.time() - start_time
                
                if not stop_flag.is_set():
                    print(f"\n✅ Thread {thread_id} completed in {elapsed:.2f}s")
                    print(f"Result: {result}")
                    # Remove from active list when completed normally
                    if thread_id in self.active_threads:
                        del self.active_threads[thread_id]
                # If stopped, don't delete here - let stop_thread() handle it
        else:
            print(f"❌ Unknown task type: {task_type}")
            return None
        
        thread = threading.Thread(target=worker, daemon=True)
        self.active_threads[thread_id] = (thread, stop_flag, task_name)
        thread.start()
        
        print(f"🆔 Thread ID: {thread_id}")
        return thread_id ,thread

    def stop_thread(self, thread_id):
        """Stop a specific thread by ID"""
        if thread_id in self.active_threads:
            thread, stop_flag, task_name = self.active_threads[thread_id]
            print(f"\n⏸️ Stopping Thread {thread_id} ({task_name})...")
            stop_flag.set()
            thread.join(timeout=2)
            del self.active_threads[thread_id]
            print(f"✅ Thread {thread_id} removed.")
        else:
            print(f"❌ Thread ID {thread_id} not found.")

    def stop_process(self, pid):
        """Stop a specific process by PID"""
        if pid in self.active_processes:
            process, task_name, _ = self.active_processes[pid]
            print(f"\n⏹️ Terminating Process {pid} ({task_name})...")
            process.terminate()
            process.join(timeout=2)
            del self.active_processes[pid]
            print(f"✅ Process {pid} terminated.")
        else:
            print(f"❌ PID {pid} not found.")

    def run_with_process(self, task_type='primes', **kwargs):
        """Run a task using multiprocessing"""
        result_queue = multiprocessing.Queue()
        
        if task_type == 'primes':
            start = kwargs.get('start', 1)
            end = kwargs.get('end', 100000)
            task_name = f"Find Primes ({start}-{end})"
            process = multiprocessing.Process(
                target=_process_worker_primes, 
                args=(start, end, result_queue),
                daemon=True
            )
        elif task_type == 'computation':
            iterations = kwargs.get('iterations', 1000000)
            task_name = f"Heavy Computation ({iterations} iterations)"
            process = multiprocessing.Process(
                target=_process_worker_computation,
                args=(iterations, result_queue),
                daemon=True
            )
        else:
            print(f"❌ Unknown task type: {task_type}")
            return None

        process.start()
        pid = process.pid
        self.active_processes[pid] = (process, task_name, result_queue)
        print(f"🚀 Process started: {task_name} (PID: {pid})")
        
        def result_reader():
            process.join()  
            if not result_queue.empty():
                status, data = result_queue.get()
                if status == 'success':
                    if task_type == 'primes':
                        print(f"\n✅ Process {pid} completed")
                        print(f"Found {len(data)} primes")
                    elif task_type == 'computation':
                        print(f"\n✅ Process {pid} completed")
                        print(f"Result: {data}")
                else:
                    print(f"\n❌ Process {pid} error: {data}")
            if pid in self.active_processes:
                del self.active_processes[pid]
        
        threading.Thread(target=result_reader, daemon=True).start()
        
        return pid, process
