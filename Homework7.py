# Parameters and explanation
# split_logs(machines)
#   machines: dict mapping machine name -> log file name.
#   Reads each log line by line (skipping blank lines), writes each entry to info.log,
#   warning.log, or error.log with "<machine> | " in front, and returns
#   {machine: {"INFO": n, "WARNING": n, "ERROR": n}}.
# print_report(counts, error_file="error.log")
#   counts: the dict returned by split_logs.
#   error_file: file whose lines are listed (indented two spaces) under the report.
#   Prints one status line per machine, a totals line, and the error listing.
#
# Rules
# Use a with statement for every file you open.
# Submission, you can choose either one of the two following options:
# One file per problem: CS1350_HW7_FirstLast_p1.py, CS1350_HW7_FirstLast_p2.py,
#CS1350_HW7_FirstLast_p3.py.

# One file for all three problems: CS1350_HW7_FirstLast.py
# Problem 1: Security Log Splitter and Status Report (50 points)
# File Lecture 1 — use only plain text file operations. Do not use csv, json, or pickle in this problem.
# Your company has two machines, and each one writes a security log. Every log line has this form:
# 2026-10-05 08:03:45 [WARNING] Failed login attempt for user root
# The level in square brackets is always [INFO], [WARNING], or [ERROR]. A log file may contain blank lines,
# which must be ignored.
# Write two functions.
# split_logs(machines)
# machines is a dictionary that maps a machine name to its log file name, for example {"server_a":
# "server_a.log", "server_b": "server_b.log"}.
# Read each machine's log line by line.
# Write every entry to one of three output files according to its level: info.log, warning.log, or
# error.log.

# In the output files, put the machine name and " | " in front of each line so you can tell where it came from.
# server_a | 2026-10-05 08:03:45 [WARNING] Failed login attempt for user root
# The three output files are created fresh on every run (old contents are replaced). Machines are
# processed in dictionary order, and lines keep their original order within each machine.
# Return a nested dictionary of counts: {machine: {"INFO": n, "WARNING": n, "ERROR": n}}.
# print_report(counts, error_file="error.log")
# Print a status report in exactly the format shown in the expected output.
# One line per machine with its total entries, the count for each level, and a status:
# CRITICAL — 2 or more errors
# NEEDS ATTENTION — fewer than 2 errors, but at least 1 error or warning
# OK — no errors and no warnings
# A totals line for all machines combined.
# Every line of error_file, indented by two spaces.
# The long separator lines are 40 characters (= and -).


# Hint: you can open all three output files in one with statement, and test for a level with "[ERROR]" in line.
# Grading:
# Reads both logs line by line with with and skips blank lines: 8 pts
# info.log, warning.log, error.log contain the correct lines with the machine prefix: 15 pts
# split_logs returns the correct nested counts dictionary: 7 pts
# print_report per-machine lines with correct status: 10 pts
# print_report totals line and error listing read from error_file: 7 pts
# Exact output format; clear, readable code: 3 pts

def split_logs(machines):
    """
    Split each machine's log into info.log, warning.log, and error.log.
    Args:
    machines: dict mapping machine name -> log file name
    Returns:
        dict {machine: {"INFO": n, "WARNING": n, "ERROR": n}}
    """
    counts = {}
    with open("info.log", "w") as info_out, \
            open("warning.log", "w") as warning_out, \
            open("error.log", "w") as error_out:
        outputs = {"INFO": info_out, "WARNING": warning_out, "ERROR": error_out}
        for machine, log_name in machines.items():
            counts[machine] = {"INFO": 0, "WARNING": 0, "ERROR": 0}
            with open(log_name, "r") as log:
                for line in log:
                    line = line.rstrip("\n")
                    if not line.strip():
                        continue
                    for level, out in outputs.items():
                        if "[" + level + "]" in line:
                            out.write(machine + " | " + line + "\n")
                            counts[machine][level] += 1
                            break
    return counts


def print_report(counts, error_file="error.log"):
    """Print the security status report."""
    totals = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    print("SECURITY LOG REPORT")
    print("=" * 40)
    for machine, c in counts.items():
        total = c["INFO"] + c["WARNING"] + c["ERROR"]
        if c["ERROR"] >= 2:
            status = "CRITICAL"
        elif c["ERROR"] >= 1 or c["WARNING"] >= 1:
            status = "NEEDS ATTENTION"
        else:
            status = "OK"
        print(f"{machine}: {total} entries | INFO {c['INFO']} | "
              f"WARNING {c['WARNING']} | ERROR {c['ERROR']} | Status: {status}")
        for level in totals:
            totals[level] += c[level]
    print("-" * 40)
    print(f"Total: {sum(totals.values())} entries | INFO {totals['INFO']} | "
          f"WARNING {totals['WARNING']} | ERROR {totals['ERROR']}")
    print(f"Errors (see {error_file}):")
    with open(error_file, "r") as f:
        for line in f:
            print("  " + line.rstrip("\n"))


# Test cases
with open("server_a.log", "w") as f:
    f.write("2026-10-05 08:01:12 [INFO] User bob logged in\n")
    f.write("2026-10-05 08:03:45 [WARNING] Failed login attempt for user root\n")
    f.write("2026-10-05 08:03:59 [WARNING] Failed login attempt for user root\n")
    f.write("2026-10-05 08:04:10 [ERROR] Account root locked after repeated failures\n")
    f.write("2026-10-05 08:15:30 [INFO] Firewall rules reloaded\n")
    f.write("2026-10-05 08:52:11 [INFO] User alice logged out\n")
with open("server_b.log", "w") as f:
    f.write("2026-10-05 08:00:05 [INFO] System boot complete\n")
    f.write("2026-10-05 08:20:41 [ERROR] Disk encryption service failed to start\n")
    f.write("2026-10-05 08:21:02 [WARNING] Unencrypted volume mounted\n")
    f.write("2026-10-05 08:45:19 [INFO] User bob logged in\n")
    f.write("2026-10-05 09:10:33 [ERROR] Unauthorized access attempt on port 22\n")
    f.write("\n")
    f.write("2026-10-05 09:30:00 [INFO] Backup completed\n")
counts = split_logs({"server_a": "server_a.log", "server_b": "server_b.log"})
print(counts)
# {'server_a': {'INFO': 3, 'WARNING': 2, 'ERROR': 1}, 'server_b': {'INFO': 3,
# 'WARNING': 1, 'ERROR': 2}}
with open("warning.log", "r") as f:
    print(f.read())
# server_a | 2026-10-05 08:03:45 [WARNING] Failed login attempt for user root
# server_a | 2026-10-05 08:03:59 [WARNING] Failed login attempt for user root
# server_b | 2026-10-05 08:21:02 [WARNING] Unencrypted volume mounted
print_report(counts)
# SECURITY LOG REPORT
# ========================================
# server_a: 6 entries | INFO 3 | WARNING 2 | ERROR 1 | Status: NEEDS ATTENTION
# server_b: 6 entries | INFO 3 | WARNING 1 | ERROR 2 | Status: CRITICAL
# ----------------------------------------
# Total: 12 entries | INFO 6 | WARNING 3 | ERROR 3
# Errors (see error.log):
#   server_a | 2026-10-05 08:04:10 [ERROR] Account root locked after repeated failures
#   server_b | 2026-10-05 08:20:41 [ERROR] Disk encryption service failed to start
#   server_b | 2026-10-05 09:10:33 [ERROR] Unauthorized access attempt on port 22






# Problem 2: Incident Tracker (50 points)
# Parameters and explanation
# load_incidents(csv_file)
#   csv_file: CSV file name containing incident records.
#   Skips the header and returns one dictionary per incident with an integer id.
# save_summary(incidents, json_file)
#   incidents: list returned by load_incidents.
#   json_file: output file where an indented JSON summary is saved.
#   Returns {"total": n, "by_machine": ..., "by_severity": ..., "high_ids": [...]}.
# archive(incidents, folder)
#   incidents: list of incident dictionaries.
#   folder: directory in which incidents.pkl and one JSON file per machine are saved.
#   Creates the directory if needed and returns a sorted list of created file names.
# load_archive(folder)
#   folder: directory containing incidents.pkl.
#   Opens and returns the pickled incident list.
#
# File Lecture 2 — CSV, JSON, pickle, and directories.
# The security team records incidents in a CSV file with a header line:
# id,machine,severity,description
# 1,server_a,high,Account root locked
# Descriptions never contain commas. You may parse the file by hand with split(",") or use the csv module.
# Write four functions.
# 1. load_incidents(csv_file) — reads the CSV file and returns a list of dictionaries, one per incident,
# with keys "id", "machine", "severity", "description". The id must be an integer. The header line
# is not an incident.
# 2. save_summary(incidents, json_file) — builds the summary dictionary below, saves it to
# json_file as JSON with indent=2, and returns it.
# "total": number of incidents
# "by_machine": dictionary mapping each machine to its number of incidents
# "by_severity": dictionary mapping each severity to its number of incidents
# "high_ids": list of the ids of all high severity incidents, in file order
# 3. archive(incidents, folder) — creates folder if it does not exist (no error if it already does), then:
# saves the whole incident list with pickle to incidents.pkl inside the folder
# saves one JSON file per machine inside the folder, named <machine>.json, containing the list of
# that machine's incidents
# returns a sorted list of the file names in the folder
# Build every path with os.path.join (or pathlib).
# 4. load_archive(folder) — loads and returns the incident list from incidents.pkl inside folder.

# Grading:
# load_incidents parses the CSV, skips the header, converts id to int: 12 pts
# save_summary builds the correct summary and writes valid JSON with indent=2: 14 pts
# archive creates the folder safely, pickles in binary mode, writes one JSON file per machine: 14 pts
# load_archive restores the list with pickle: 5 pts
# Paths built with os.path.join / pathlib; with used for every file: 5 pts

import json
import pickle
import os


def load_incidents(csv_file):
    """Return a list of incident dicts read from the CSV file."""
    incidents = []
    with open(csv_file, "r") as f:
        header = f.readline()
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            incident_id, machine, severity, description = line.split(",", 3)
            incidents.append({
                "id": int(incident_id),
                "machine": machine,
                "severity": severity,
                "description": description,
            })
    return incidents


def save_summary(incidents, json_file):
    """Save a summary to a JSON file and return the summary dict."""
    summary = {
        "total": len(incidents),
        "by_machine": {},
        "by_severity": {},
        "high_ids": [],
    }
    for incident in incidents:
        machine = incident["machine"]
        severity = incident["severity"]
        summary["by_machine"][machine] = summary["by_machine"].get(machine, 0) + 1
        summary["by_severity"][severity] = summary["by_severity"].get(severity, 0) + 1
        if severity == "high":
            summary["high_ids"].append(incident["id"])
    with open(json_file, "w") as f:
        json.dump(summary, f, indent=2)
    return summary


def archive(incidents, folder):
    """Pickle all incidents and write one JSON file per machine into folder."""
    os.makedirs(folder, exist_ok=True)

    pickle_path = os.path.join(folder, "incidents.pkl")
    with open(pickle_path, "wb") as f:
        pickle.dump(incidents, f)

    incidents_by_machine = {}
    for incident in incidents:
        machine = incident["machine"]
        incidents_by_machine.setdefault(machine, []).append(incident)

    for machine, machine_incidents in incidents_by_machine.items():
        machine_path = os.path.join(folder, machine + ".json")
        with open(machine_path, "w") as f:
            json.dump(machine_incidents, f, indent=2)

    return sorted(os.listdir(folder))


def load_archive(folder):
    """Return the incident list stored in folder/incidents.pkl."""
    pickle_path = os.path.join(folder, "incidents.pkl")
    with open(pickle_path, "rb") as f:
        return pickle.load(f)


# Test cases
with open("incidents.csv", "w") as f:
    f.write("id,machine,severity,description\n")
    f.write("1,server_a,high,Account root locked\n")
    f.write("2,server_b,high,Disk encryption failed\n")
    f.write("3,server_b,low,Unencrypted volume mounted\n")
    f.write("4,server_a,medium,Repeated failed logins\n")
    f.write("5,server_b,high,Unauthorized access on port 22\n")
incidents = load_incidents("incidents.csv")
print(len(incidents))
# 5
print(incidents[0])
# {'id': 1, 'machine': 'server_a', 'severity': 'high',
#  'description': 'Account root locked'}
summary = save_summary(incidents, "summary.json")
print(summary)
# {'total': 5, 'by_machine': {'server_a': 2, 'server_b': 3},
# 'by_severity': {'high': 3, 'low': 1, 'medium': 1}, 'high_ids': [1, 2, 5]}
with open("summary.json", "r") as f:
    print(json.load(f) == summary)
# True
print(archive(incidents, "archive"))
# ['incidents.pkl', 'server_a.json', 'server_b.json']
with open(os.path.join("archive", "server_a.json"), "r") as f:
    print([item["id"] for item in json.load(f)])
# [1, 4]
restored = load_archive("archive")
print(restored == incidents)
# True


# Problem 3 (Bonus): Workspace Organizer and Backup System (50 bonus points)
# Parameters and explanation
# organize(folder)
#   folder: workspace directory containing files to sort.
#   Moves only files directly inside folder based on their extension and returns
#   {"logs": [...], "data": [...], "pickles": [...], "other": [...]}.
# create_backup(source_dir, backup_root, label)
#   source_dir: complete directory tree to copy.
#   backup_root: parent directory that receives the backup.
#   label: date or name used to form backup_<label>.
#   Creates and returns the full path to the copied backup folder.
# verify_backup(source_dir, backup_dir)
#   source_dir: original directory tree.
#   backup_dir: copied directory tree to check.
#   Returns True only when every source file exists in the backup with the same size.
# cleanup_old_backups(backup_root, keep)
#   backup_root: directory containing backup_<label> folders.
#   keep: number of newest backup folders (sorted alphabetically) to preserve.
#   Permanently deletes older folders and returns the sorted deleted folder names.
#
# File Lecture 2 — paths and file system operations (os, shutil, pathlib).
# After a few weeks the team's working folder is a mess. Write four functions that tidy it up and keep backups.
# 1. organize(folder) — moves every file directly inside folder into a subfolder chosen by its extension,
# creating the subfolders as needed:
# Subfolder Extensions
# logs .log
# data .csv, .json
# pickles .pkl
# other anything else
# Existing subfolders are left alone (only files are moved). Return a dictionary with the four keys "logs",
# "data", "pickles", "other" in that order, each mapped to a sorted list of the file names moved there
# (an empty list if none).
# 2. create_backup(source_dir, backup_root, label) — copies the entire source_dir (including
# subfolders) to a new folder named backup_<label> inside backup_root, creating backup_root if
# needed. Returns the path of the new backup folder.
# 3. verify_backup(source_dir, backup_dir) — returns True if every file anywhere under source_dir
# also exists at the same relative location under backup_dir with the same size in bytes; otherwise False.
# 4. cleanup_old_backups(backup_root, keep) — keeps only the keep newest backups in
# backup_root and permanently deletes the rest. Backup labels are dates, so sorting the folder names
# alphabetically puts the oldest first. Returns a sorted list of the folder names that were deleted.

# Hints: os.path.splitext(name)[1] gives the extension; os.path.isfile(path) tells files from folders;
# shutil.move, shutil.copytree, and shutil.rmtree do the moving, copying, and deleting; os.walk visits
# every subfolder, and os.path.relpath(path, source_dir) gives a file's location relative to the source.
# Careful: shutil.rmtree deletes permanently. Print the path you are about to delete while you are
# testing.
# Grading:
# organize moves files to the correct subfolders and returns the correct dictionary: 15 pts
# create_backup copies the whole tree to backup_<label> and returns the path: 10 pts
# verify_backup checks every file in every subfolder, including sizes: 12 pts
# cleanup_old_backups deletes only the oldest backups and returns their names: 10 pts
# Paths built with os.path.join / pathlib; clear, readable code: 3 pts
# Submission Checklist
# Every open() is inside a with statement
# Problem 1 uses no csv, json, or pickle
# Function names and parameters are unchanged
# The test code at the bottom of each file runs without errors, including when run a second time
# Your output matches the expected output in the comments

import os
import shutil

def organize(folder):
    """Move files into logs/, data/, pickles/, other/ by extension."""
    moved = {"logs": [], "data": [], "pickles": [], "other": []}
    for category in moved:
        os.makedirs(os.path.join(folder, category), exist_ok=True)

    for name in os.listdir(folder):
        source_path = os.path.join(folder, name)
        if not os.path.isfile(source_path):
            continue

        extension = os.path.splitext(name)[1].lower()
        if extension == ".log":
            category = "logs"
        elif extension in (".csv", ".json"):
            category = "data"
        elif extension == ".pkl":
            category = "pickles"
        else:
            category = "other"

        destination = os.path.join(folder, category, name)
        shutil.move(source_path, destination)
        moved[category].append(name)

    for category in moved:
        moved[category].sort()
    return moved


def create_backup(source_dir, backup_root, label):
    """Copy source_dir to backup_root/backup_<label>; return the new path."""
    os.makedirs(backup_root, exist_ok=True)
    backup_dir = os.path.join(backup_root, "backup_" + label)
    shutil.copytree(source_dir, backup_dir)
    return backup_dir


def verify_backup(source_dir, backup_dir):
    """Return True if every file under source_dir is in backup_dir with the same size."""
    for current_dir, subdirs, files in os.walk(source_dir):
        relative_dir = os.path.relpath(current_dir, source_dir)
        for name in files:
            source_file = os.path.join(current_dir, name)
            if relative_dir == ".":
                backup_file = os.path.join(backup_dir, name)
            else:
                backup_file = os.path.join(backup_dir, relative_dir, name)

            if not os.path.isfile(backup_file):
                return False
            if os.path.getsize(source_file) != os.path.getsize(backup_file):
                return False
    return True


def cleanup_old_backups(backup_root, keep):
    """Delete all but the newest `keep` backups; return sorted names deleted."""
    backup_names = sorted(
        name for name in os.listdir(backup_root)
        if name.startswith("backup_")
        and os.path.isdir(os.path.join(backup_root, name))
    )

    keep = max(0, keep)
    delete_names = backup_names[:-keep] if keep > 0 else backup_names
    deleted = []
    for name in delete_names:
        shutil.rmtree(os.path.join(backup_root, name))
        deleted.append(name)
    return sorted(deleted)


# Test cases
# Start clean so the test can be re-run
for old in ["workspace", "backups"]:
    if os.path.exists(old):
        shutil.rmtree(old)
os.mkdir("workspace")
for name in ["a.log", "b.log", "incidents.csv", "summary.json", "incidents.pkl",
             "notes.txt"]:
    with open(os.path.join("workspace", name), "w") as f:
        f.write(f"Test file: {name}\n")
print(organize("workspace"))
# {'logs': ['a.log', 'b.log'], 'data': ['incidents.csv', 'summary.json'],
# 'pickles': ['incidents.pkl'], 'other': ['notes.txt']}
print(sorted(os.listdir("workspace")))
# ['data', 'logs', 'other', 'pickles']
for label in ["2026-10-01", "2026-10-02", "2026-10-03"]:
    path = create_backup("workspace", "backups", label)
    print(os.path.basename(path), verify_backup("workspace", path))
# backup_2026-10-01 True
# backup_2026-10-02 True
# backup_2026-10-03 True
# Damage one backup: verification must now fail
os.remove(os.path.join("backups", "backup_2026-10-03", "logs", "a.log"))
print(verify_backup("workspace", os.path.join("backups", "backup_2026-10-03")))
# False
print(cleanup_old_backups("backups", 2))
# ['backup_2026-10-01']
print(sorted(os.listdir("backups")))
# ['backup_2026-10-02', 'backup_2026-10-03']