from system_monitor import SystemMonitor
from task_runner import TaskRunner
import time


def main():
    monitor = SystemMonitor()
    runner = TaskRunner()

    while True:
        print("\n--- Python System Task Manager ---")
        print("1. Show System Info")
        print("2. Run Prime Search (Thread)")
        print("3. Run Prime Search (Process)")
        print("4. Run Heavy Computation (Thread)")
        print("5. Run Heavy Computation (Process)")
        print("6. Stop Thread")
        print("7. Stop Process")
        print("8. Compare Thread vs Process")
        print("9. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == '1':
            monitor.display_system_info()

        elif choice == '2':
            start = int(input("Start number: ") or 1)
            end = int(input("End number: ") or 500000)
            runner.run_with_thread(task_type='primes', start=start, end=end)

        elif choice == '3':
            start = int(input("Start number: ") or 1)
            end = int(input("End number: ") or 500000)
            runner.run_with_process(task_type='primes', start=start, end=end)

        elif choice == '4':
            iterations = int(input("Iterations: ") or 10000000)
            runner.run_with_thread(task_type='computation', iterations=iterations)

        elif choice == '5':
            iterations = int(input("Iterations: ") or 10000000)
            runner.run_with_process(task_type='computation', iterations=iterations)

        elif choice == '6':
            if runner.active_threads:
                print("\nActive Threads:")
                for thread_id, (_, _, task_name) in runner.active_threads.items():
                    print(f"ID: {thread_id} | {task_name}")
                try:
                    thread_id = int(input("Enter Thread ID to stop: ").strip())
                    runner.stop_thread(thread_id)
                except ValueError:
                    print("Invalid Thread ID")
            else:
                print("No active threads")

        elif choice == '7':
            if runner.active_processes:
                print("\nActive Processes:")
                for pid, (_, task_name, _) in runner.active_processes.items():
                    print(f"PID: {pid} | {task_name}")
                try:
                    pid = int(input("Enter PID to stop: ").strip())
                    runner.stop_process(pid)
                except ValueError:
                    print("Invalid PID")
            else:
                print("No active processes")


        elif choice == '8':
            print("\nRunning comparison test...")
            
            # Thread test
            thread_id, thread = runner.run_with_thread('primes', start=1, end=20000)
            thread_start = time.time()
            thread.join() 
            thread_time = time.time() - thread_start
            
            # Process test
            pid, process = runner.run_with_process('primes', start=1, end=20000)
            process_start = time.time()
            process.join()
            process_time = time.time() - process_start
            
            print(f"\n📊 Performance Comparison:")
            print(f"Thread time: {thread_time:.2f}s")
            print(f"Process time: {process_time:.2f}s")
            print(f"Difference: {abs(thread_time - process_time):.2f}s")

        elif choice == '9':
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
