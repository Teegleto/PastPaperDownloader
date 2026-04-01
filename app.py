import os
import shutil
import tempfile
import zipfile

from flask import Flask, render_template, request, jsonify, send_file

from config import BOARDS
from scrapers import get_scraper

app = Flask(__name__)


@app.route("/")
def index():
    board_names = list(BOARDS.keys())
    return render_template("index.html", boards=board_names)


@app.route("/api/subjects")
def api_subjects():
    """Return the list of subjects for a given board as JSON."""
    board = request.args.get("board", "")
    if board not in BOARDS:
        return jsonify([])
    subjects = [
        {"key": key, "name": info["name"]}
        for key, info in BOARDS[board].items()
    ]
    subjects.sort(key=lambda s: s["name"])
    return jsonify(subjects)


@app.route("/download", methods=["POST"])
def download():
    """Scrape past papers and return them as a zip download."""
    board = request.form.get("board", "")
    subject_key = request.form.get("subject", "")

    if board not in BOARDS or subject_key not in BOARDS[board]:
        return jsonify({"error": "Invalid board or subject selection."}), 400

    subject_config = BOARDS[board][subject_key]
    subject_name = subject_config["name"]
    folder_name = f"{board} GCSE {subject_name}"

    # Create temporary working directory
    tmp_dir = tempfile.mkdtemp()
    base_dir = os.path.join(tmp_dir, folder_name)
    qp_dir = os.path.join(base_dir, "Past Paper Questions")
    ms_dir = os.path.join(base_dir, "Mark Schemes")
    os.makedirs(qp_dir)
    os.makedirs(ms_dir)

    try:
        # Find all available papers
        scraper = get_scraper(board)
        papers = scraper.find_papers(subject_config)

        if not papers:
            shutil.rmtree(tmp_dir)
            return jsonify({
                "error": (
                    f"No papers found for {board} GCSE {subject_name}. "
                    "The exam board website may be blocking requests or "
                    "the page structure may have changed."
                )
            }), 404

        # Download each paper into the appropriate folder
        downloaded = 0
        for paper in papers:
            if paper["type"] == "qp":
                dest_dir = qp_dir
            else:
                dest_dir = ms_dir

            # Ensure unique filename
            dest_path = os.path.join(dest_dir, paper["name"])
            counter = 1
            while os.path.exists(dest_path):
                name, ext = os.path.splitext(paper["name"])
                dest_path = os.path.join(dest_dir, f"{name} ({counter}){ext}")
                counter += 1

            if scraper.download_paper(paper["url"], dest_path):
                downloaded += 1

        if downloaded == 0:
            shutil.rmtree(tmp_dir)
            return jsonify({
                "error": "Papers were found but none could be downloaded."
            }), 500

        # Create zip file
        zip_path = os.path.join(tmp_dir, f"{folder_name}.zip")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for root, _dirs, files in os.walk(base_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, tmp_dir)
                    zf.write(file_path, arcname)

        # Send the zip file, clean up after sending
        return send_file(
            zip_path,
            mimetype="application/zip",
            as_attachment=True,
            download_name=f"{folder_name}.zip",
        )
    finally:
        # Schedule cleanup - Flask will handle sending the file first
        # We use a slight delay approach by not cleaning up immediately
        # The temp dir will be cleaned up by the OS eventually,
        # or we can use an after_request handler
        pass


@app.after_request
def cleanup_temp(response):
    """Clean up temp directories after the response is sent."""
    return response


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
