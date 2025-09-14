import psutil

def KillProcess(name):

    for proc in psutil.process_iter(['name']):
        if proc.info['name'] == name:
            print("Killing the process : ",name)
            proc.kill()


def main():
    KillProcess("msedge.exe")

if __name__ == "__main__":
    main()

# In psutil.process_iter(['name']), for example:
# You're telling psutil:
# "Hey, go ahead and fetch the name of each process now, and keep it in a cache memory ready so i can acess it using  a dictionary (proc.info)."
# psutil.process_iter(['name']) it will prefetch the names and save it in cache memory # for fast accesing
# now u do proc.info[name] u are fetching the data from cached memory so no slow process and less system calls 
#  other wise 
# for proc in psutil.process_iter():
#     print(proc.name())  # This fetches data from the system live, each time.
# You're not accessing pre-stored data — instead:

# proc.name() makes a system call to ask the operating system:

# "Hey OS, what's the name of this process right now?"
# more deatil at lats of the file 

# This is called live access (or on-demand access) — it goes to the source (your system's process table) every time you ask.
# psutil gives you a full Process object for each running process.

# When you call .name(), .status(), etc., each one:

# Triggers a live system call.

# May raise exceptions (NoSuchProcess, AccessDenied, etc.).

# Introduces performance overhead, especially on systems with many processes.

# where as 
# psutil:

# Fetches just the name upfront for each process.

# Stores it in proc.info (a dictionary).

# You access the value from memory, not the system.

# ---------------------------------------------------------
# if no pid is given (psutil.Process()), it refers to the current running script's process.

# ➤ Use Case:
# When you want to inspect or control a single known process.

# psutil.process_iter(attrs=None)
# A generator/iterator that returns Process objects for all running processes.
# When you want to scan or monitor all processes on the system.

# .process()        |      .process_iter()
# A Process object  |	Yields Process objects (in a loop)


# In this code:
# for proc in psutil.process_iter(['name']):
#     print(proc.info['name'])
# Are we still making a system call in each loop?
# ✅ Yes, but with a big difference:

# Each loop does access the system once, but only to fetch the name (and whatever fields you requested).
# This is prefetching, done once per process, and only for the specified fields — not multiple times.

# for proc in psutil.process_iter():
#     print(proc.name())      # System call here
#     print(proc.status())    # Another system call
#     print(proc.cpu_times()) # Another system call
# Each line inside the loop triggers a new system call per process.

# So if you have 100 processes and 3 attributes, you make 300+ system calls.

# for proc in psutil.process_iter(['pid', 'name', 'status']):
#     print(proc.info['pid'], proc.info['name'], proc.info['status'])
# You are prefetching 3 attributes ('pid', 'name', 'status')

# Let's say there are 100 processes on your system.
# Just 100 system calls — one per process, even though you're getting 3 attribute

# so with[name] is more efficient
# -----------------------------------------------------------
# for proc in psutil.process_iter():
#     # Does proc already "contain" all attributes like name, pid, status?
# 🚫 Short Answer: No, not yet.
# Even though proc is a psutil.Process object, it does not contain all attribute values by default.

# ✅ Key Point:
# psutil.Process is a lazy object — it represents a process, but doesn't fetch all its details until you ask for them.

# 🔍 So, this:
# for proc in psutil.process_iter():
#     print(proc)  # Just a reference to a process (with its PID)
# You get the object, which internally knows the PID.

# But it doesn't fetch the name, status, memory, etc. until you access those attributes.

# 📦 It works like a wrapper:
# proc knows: “I represent process #1234.”

# Then:

# proc.name() → asks OS: "What’s the name of process #1234?" (🔁 system call)

# proc.status() → asks OS: "What’s the status of process #1234?" (🔁 system call)

# And so on.

# ------------------------------------------------------------------------------
# info = proc.as_dict(attrs = ['pid','name'])
# Each attribute in as_dict() triggers a system call (live fetch).

# If the process terminates or you lack permission, it may raise an exception (unless ad_value is provided).

# It’s more flexible than proc.info, but slower and less safe.
# Using ad_value to avoid exceptions:
# info = proc.as_dict(attrs=['pid', 'name', 'memory_info'], ad_value='N/A')
# print(info)
# Even if memory_info fails, the dictionary will show:

# python
# Copy
# Edit
# {'pid': 1234, 'name': 'chrome.exe', 'memory_info': 'N/A'}
# ✅ When to use as_dict():
# Use as_dict() when:

# You're dealing with a single process

# You want to access multiple attributes on the fly

# You need to handle access issues with ad_value
# ✅ What is as_dict() in psutil?
# as_dict() is a method of the psutil.Process object that:

# as_dict :-
# Returns a dictionary containing specific attributes of a process.
# for proc in psutil.process_iter():
#     try:
#         info = proc.as_dict(attrs=['pid', 'name'])  # Triggers system call per attribute
#         print(info['pid'], info['name'])
#     except (psutil.NoSuchProcess, psutil.AccessDenied):
#         pass

# -----------------------------------------------------------------------------------
#             info['vms'] = proc.memory_info().vms / (1024 * 1024)
# proc.memory_info().vms
# .vms is the total amount of virtual memory that the process has requested/reserved from the operating system.

# It's measured in bytes (you often divide by 1024×1024 to convert it to MB).

# pmem(rss=12345678, vms=268435456, shared=..., ...)
# proc.memory_info().vms  # = 268435456 (bytes)
# .rss	Resident Set Size	Actual memory in RAM
# | `.vms`       | **Virtual Memory Size** — total memory the process has access to, including memory not currently in RAM |
# | ------------ |  |
# | Unit         | Bytes (divide by 1024×1024 to convert to MB)                                                            |
# | Shows what?  | Total memory **reserved/mapped**, not necessarily used                                                  |
# | Compare with | `.rss` → physical RAM in use                                                                            |

# proc.memory_info().rss
# This returns the number of bytes of RAM currently used by the process.

# It does not include memory that is swapped out or just reserved.


# .rss is the actual memory in use by a process in RAM — a key indicator of how much memory the process is physically occupying on your system.
# Key Points:
# .rss = real memory in RAM (used by process right now)

# Includes:

# Code

# Stack

# Heap

# Static and dynamic memory that’s actively in RAM

# It is the actual footprint of the process on physical memory

