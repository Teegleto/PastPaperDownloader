#!/usr/bin/env python3
"""
GCSE Past Paper Downloader - Interactive Terminal Interface

Run with: python cli.py
"""

import os
import sys
import shutil
import tempfile
import zipfile

from config import BOARDS
from scrapers import get_scraper

# ANSI colour codes
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
MAGENTA = "\033[35m"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_header():
    print(f"{BOLD}{CYAN}")
    print("  ╔══════════════════════════════════════════╗")
    print("  ║     GCSE Past Paper Downloader           ║")
    print("  ╚══════════════════════════════════════════╝")
    print(f"{RESET}")


def pick_option(prompt, options):
    """Display a numbered list and return the user's choice (key, value)."""
    print(f"\n  {BOLD}{prompt}{RESET}\n")
    for i, (key, label) in enumerate(options, 1):
        print(f"    {CYAN}{i:>3}{RESET}  {label}")
    print()

    while True:
        try:
            raw = input(f"  {DIM}Enter number (or 'q' to quit):{RESET} ").strip()
            if raw.lower() == "q":
                print(f"\n  {DIM}Goodbye!{RESET}\n")
                sys.exit(0)
            choice = int(raw)
            if 1 <= choice <= len(options):
                return options[choice - 1]
            print(f"  {RED}Please enter a number between 1 and {len(options)}.{RESET}")
        except ValueError:
            print(f"  {RED}Please enter a valid number.{RESET}")


def progress_bar(current, total, width=30):
    """Return a text progress bar string."""
    filled = int(width * current / total) if total else 0
    bar = "█" * filled + "░" * (width - filled)
    pct = (current / total * 100) if total else 0
    return f"  [{GREEN}{bar}{RESET}] {pct:5.1f}%  {current}/{total}"


def main():
    clear_screen()
    print_header()

    # ── Step 1: Pick exam board ──────────────────────────────────────────
    board_options = [(name, name) for name in BOARDS]
    board_key, board_name = pick_option("Select an exam board:", board_options)

    # ── Step 2: Qualification (fixed as GCSE for now) ────────────────────
    print(f"\n  {DIM}Qualification:{RESET} {BOLD}GCSE{RESET}")

    # ── Step 3: Pick subject ─────────────────────────────────────────────
    subjects = sorted(BOARDS[board_key].items(), key=lambda x: x[1]["name"])
    subject_options = [(key, info["name"]) for key, info in subjects]
    subject_key, subject_name = pick_option(
        f"Select a subject ({board_name}):", subject_options
    )

    subject_config = BOARDS[board_key][subject_key]
    folder_name = f"{board_name} GCSE {subject_name}"

    # ── Confirm ──────────────────────────────────────────────────────────
    print(f"\n  {BOLD}You selected:{RESET}")
    print(f"    Board:   {CYAN}{board_name}{RESET}")
    print(f"    Subject: {CYAN}{subject_name}{RESET}")
    print(f"    Spec:    {DIM}{subject_config['spec_code']}{RESET}")
    print()

    confirm = input(f"  {DIM}Press Enter to start downloading (or 'q' to quit):{RESET} ").strip()
    if confirm.lower() == "q":
        print(f"\n  {DIM}Goodbye!{RESET}\n")
        sys.exit(0)

    # ── Step 4: Scrape and download ──────────────────────────────────────
    print(f"\n  {YELLOW}Searching for papers on {board_name}...{RESET}")
    if board_key == "AQA" and subject_config.get("paper_codes"):
        print(f"  {DIM}Checking AQA filestore URLs (this may take a moment)...{RESET}")

    scraper = get_scraper(board_key)

    try:
        papers = scraper.find_papers(subject_config)
    except Exception as e:
        print(f"\n  {RED}Error searching for papers: {e}{RESET}\n")
        sys.exit(1)

    if not papers:
        print(f"\n  {RED}No papers found for {board_name} GCSE {subject_name}.{RESET}")
        print(f"  {DIM}The exam board website may be blocking requests")
        print(f"  or the page structure may have changed.{RESET}\n")
        sys.exit(1)

    qp_count = sum(1 for p in papers if p["type"] == "qp")
    ms_count = sum(1 for p in papers if p["type"] == "ms")
    print(f"  {GREEN}Found {len(papers)} papers{RESET} ({qp_count} question papers, {ms_count} mark schemes)")

    # Create output directories
    output_dir = os.path.join(os.getcwd(), folder_name)
    qp_dir = os.path.join(output_dir, "Past Paper Questions")
    ms_dir = os.path.join(output_dir, "Mark Schemes")
    os.makedirs(qp_dir, exist_ok=True)
    os.makedirs(ms_dir, exist_ok=True)

    # Download papers with progress
    print(f"\n  {YELLOW}Downloading papers...{RESET}\n")
    downloaded = 0
    failed = 0

    for i, paper in enumerate(papers, 1):
        dest_dir = qp_dir if paper["type"] == "qp" else ms_dir

        # Ensure unique filename
        dest_path = os.path.join(dest_dir, paper["name"])
        counter = 1
        while os.path.exists(dest_path):
            name, ext = os.path.splitext(paper["name"])
            dest_path = os.path.join(dest_dir, f"{name} ({counter}){ext}")
            counter += 1

        # Show progress
        print(f"\r{progress_bar(i, len(papers))}  {DIM}{paper['name'][:40]}{RESET}", end="", flush=True)

        if scraper.download_paper(paper["url"], dest_path):
            downloaded += 1
        else:
            failed += 1

    print(f"\r{progress_bar(len(papers), len(papers))}  {GREEN}Done!{RESET}          ")

    if downloaded == 0:
        print(f"\n  {RED}No papers could be downloaded.{RESET}\n")
        shutil.rmtree(output_dir, ignore_errors=True)
        sys.exit(1)

    # ── Step 5: Create zip ───────────────────────────────────────────────
    print(f"\n  {YELLOW}Creating zip archive...{RESET}")
    zip_path = os.path.join(os.getcwd(), f"{folder_name}.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _dirs, files in os.walk(output_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, os.getcwd())
                zf.write(file_path, arcname)

    # Clean up the unzipped folder
    shutil.rmtree(output_dir, ignore_errors=True)

    # ── Summary ──────────────────────────────────────────────────────────
    zip_size = os.path.getsize(zip_path) / (1024 * 1024)
    print(f"\n  {BOLD}{GREEN}Download complete!{RESET}\n")
    print(f"    {BOLD}Downloaded:{RESET}  {downloaded} papers ({failed} failed)")
    print(f"    {BOLD}Zip file:{RESET}    {zip_path}")
    print(f"    {BOLD}Size:{RESET}        {zip_size:.1f} MB")
    print(f"\n  {DIM}The zip contains:{RESET}")
    print(f"    {folder_name}/")
    print(f"      Past Paper Questions/  ({qp_count} files)")
    print(f"      Mark Schemes/          ({ms_count} files)")
    print()


if __name__ == "__main__":
    main()
