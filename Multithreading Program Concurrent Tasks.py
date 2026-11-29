import threading
import time


def download_files(file_count):
    for i in range(1, file_count + 1):
        print(f"[Thread-1: Downloader] Downloading file {i}/{file_count}...")
        time.sleep(1)  # Simulates network I/O delay
    print("[Thread-1: Downloader] All downloads complete!")


def process_logs(log_count):
    for i in range(1, log_count + 1):
        print(f"[Thread-2: LogProcessor] Analyzing log batch {i}/{log_count}...")
        time.sleep(1.5)  # Simulates disk I/O delay
    print("[Thread-2: LogProcessor] Log processing complete!")


if __name__ == "__main__":
    start_time = time.time()

    # 1. Create threads targeting separate functions
    t1 = threading.Thread(target=download_files, args=(3,))
    t2 = threading.Thread(target=process_logs, args=(2,))

    # 2. Start both threads concurrently
    t1.start()
    t2.start()

    # 3. Wait for both threads to finish before moving past this point
    t1.join()
    t2.join()

    elapsed = time.time() - start_time
    print(f"\nAll concurrent tasks finished in {elapsed:.2f} seconds.")
