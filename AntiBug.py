import os
import shutil
import time
import random
import sys

WA_PATHS = [
    "/storage/emulated/0/Android/media/com.whatsapp/WhatsApp","/storage/emulated/0/Android/data/com.whatsapp/cache"
]
TARGET_FOLDERS = [".Shared", ".shared", ".StickerThumbs", ".StrickerThumbs", ".Thumbs", "Media", "Trash", "Backups", ".trash", ".Databases","Databases", "Cached Voice Notes", "gif"]

def loading_bar(current, total, text="Scanning"):
    percent = int((current / total) * 100)
    bar_length = 35
    filled = int(bar_length * current // total)
    bar = "█" * filled + "░" * (bar_length - filled)
    sys.stdout.write(f"\r{text} |{bar}| {percent}% ")
    sys.stdout.flush()

def get_all_files(path):
    files = []
    for dirpath, _, filenames in os.walk(path):
        for f in filenames:
            files.append(os.path.join(dirpath, f))
    return files

def get_folder_size(path):
    total = 0
    for dirpath, _, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            try:
                total += os.path.getsize(fp)
            except:
                pass
    return total

def format_size(bytes_size):
    for unit in ['B','KB','MB','GB','TB']:
        if bytes_size < 1024:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024
    return f"{bytes_size:.2f} PB"

print(" Anti Bug Whatsapp\nInitializing...\n")
time.sleep(1)

total_freed = 0

for base_path in WA_PATHS:
    if not os.path.exists(base_path):
        print(f"⏭️ {base_path} → Not found\n")
        continue
    
    print(f" Scanning path: {base_path}\n")
    
    for folder in TARGET_FOLDERS:
        path = os.path.join(base_path, folder)
        if not os.path.exists(path):
            continue
        
        size_before = get_folder_size(path)
        files = get_all_files(path)
        total_files = len(files)
        if total_files == 0:
            continue
        
        print(f"→ Accessing {folder} | {total_files} files | {format_size(size_before)} detected")
        
        for i, file in enumerate(files, 1):
            try:
                os.remove(file)
            except:
                pass
            
            loading_bar(i, total_files, "Purging")
            time.sleep(random.uniform(0.05, 0.15))
        
        shutil.rmtree(path)
        os.makedirs(path, exist_ok=True)
        total_freed += size_before
        print(f" ✅ Purge complete | Freed: {format_size(size_before)}\n")
        time.sleep(0.3)

print("\n" + "="*40)
for i in range(101):
    bar = "█" * int(i/3) + "░" * (33 - int(i/3))
    sys.stdout.write(f"\rFinalizing |{bar}| {i}%")
    sys.stdout.flush()
    time.sleep(0.04)

print("\n\n💀 ITULAH HARGA SEBUAH KEBEBASAN. 💀")
print(f"🧹 Total Storage Freed: {format_size(total_freed)}")
print("📱 Storage optimized")
print("="*40)