import os
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    yt_dlp = None

APP_NAME = "Insta HD Downloader"

class DownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("720x520")
        self.root.minsize(620, 460)
        self.root.configure(bg="#10131a")
        self.folder = str(Path.home() / "Downloads" / "Instagram")
        Path(self.folder).mkdir(parents=True, exist_ok=True)
        self.url_var = tk.StringVar()
        self.folder_var = tk.StringVar(value=self.folder)
        self.status_var = tk.StringVar(value="Ready")
        self.cookie_var = tk.StringVar(value="")
        self._build()

    def _build(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#10131a")
        style.configure("TLabel", background="#10131a", foreground="#f4f6fb", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 22, "bold"), foreground="#ffffff")
        style.configure("Sub.TLabel", foreground="#aab2c5")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9)
        style.configure("Accent.TButton", background="#e1306c", foreground="white")
        style.map("Accent.TButton", background=[("active", "#c5285b")])
        style.configure("TEntry", padding=9)

        outer = ttk.Frame(self.root, padding=24)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="INSTA HD DOWNLOADER", style="Title.TLabel").pack(anchor="w")
        ttk.Label(outer, text="Download the highest available quality from links you are allowed to access.",
                  style="Sub.TLabel").pack(anchor="w", pady=(4, 22))

        ttk.Label(outer, text="Instagram URL").pack(anchor="w")
        url_row = ttk.Frame(outer)
        url_row.pack(fill="x", pady=(6, 16))
        self.url_entry = ttk.Entry(url_row, textvariable=self.url_var)
        self.url_entry.pack(side="left", fill="x", expand=True)
        ttk.Button(url_row, text="Paste", command=self.paste).pack(side="left", padx=(8, 0))

        ttk.Label(outer, text="Save location").pack(anchor="w")
        folder_row = ttk.Frame(outer)
        folder_row.pack(fill="x", pady=(6, 16))
        ttk.Entry(folder_row, textvariable=self.folder_var, state="readonly").pack(side="left", fill="x", expand=True)
        ttk.Button(folder_row, text="Browse", command=self.browse).pack(side="left", padx=(8, 0))

        ttk.Label(outer, text="Optional: browser cookies (for content your account can access)",
                  style="Sub.TLabel").pack(anchor="w")
        cookie_row = ttk.Frame(outer)
        cookie_row.pack(fill="x", pady=(6, 18))
        ttk.Entry(cookie_row, textvariable=self.cookie_var).pack(side="left", fill="x", expand=True)
        ttk.Button(cookie_row, text="Choose cookies.txt", command=self.choose_cookies).pack(side="left", padx=(8, 0))

        self.progress = ttk.Progressbar(outer, mode="indeterminate")
        self.progress.pack(fill="x", pady=(4, 12))
        ttk.Button(outer, text="DOWNLOAD HD", style="Accent.TButton", command=self.start_download).pack(fill="x")

        ttk.Label(outer, textvariable=self.status_var, style="Sub.TLabel").pack(anchor="w", pady=(18, 4))
        ttk.Label(outer, text="Supports public posts, carousels and supported reel media/cover. "
                  "Private, deleted, age-restricted or login-blocked content may not download.",
                  style="Sub.TLabel", wraplength=650).pack(anchor="w", pady=(12, 0))

    def paste(self):
        try:
            self.url_var.set(self.root.clipboard_get().strip())
        except tk.TclError:
            self.status_var.set("Clipboard is empty.")

    def browse(self):
        chosen = filedialog.askdirectory(initialdir=self.folder)
        if chosen:
            self.folder = chosen
            self.folder_var.set(chosen)

    def choose_cookies(self):
        chosen = filedialog.askopenfilename(filetypes=[("Cookie text file", "*.txt"), ("All files", "*.*")])
        if chosen:
            self.cookie_var.set(chosen)

    def start_download(self):
        url = self.url_var.get().strip()
        if not url.startswith(("https://www.instagram.com/", "https://instagram.com/")):
            messagebox.showerror("Invalid URL", "Please paste a valid Instagram post, reel or carousel URL.")
            return
        if yt_dlp is None:
            messagebox.showerror("Missing package", "Install requirements first using INSTALL.bat.")
            return
        Path(self.folder_var.get()).mkdir(parents=True, exist_ok=True)
        self.progress.start(12)
        self.status_var.set("Connecting to Instagram...")
        threading.Thread(target=self.download, args=(url,), daemon=True).start()

    def download(self, url):
        def hook(data):
            if data.get("status") == "downloading":
                total = data.get("total_bytes") or data.get("total_bytes_estimate")
                downloaded = data.get("downloaded_bytes", 0)
                if total:
                    pct = int(downloaded * 100 / total)
                    self.root.after(0, lambda: self.status_var.set(f"Downloading... {pct}%"))
            elif data.get("status") == "finished":
                self.root.after(0, lambda: self.status_var.set("Saving media..."))

        opts = {
            "outtmpl": os.path.join(self.folder_var.get(), "%(uploader)s_%(id)s_%(autonumber)02d.%(ext)s"),
            "format": "best",
            "writethumbnail": False,
            "noplaylist": False,
            "ignoreerrors": True,
            "quiet": True,
            "no_warnings": True,
            "progress_hooks": [hook],
            "windowsfilenames": True,
        }
        cookies = self.cookie_var.get().strip()
        if cookies:
            if not os.path.isfile(cookies):
                self.finish(False, "Cookies file not found.")
                return
            opts["cookiefile"] = cookies

        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=True)
            if info:
                self.finish(True, "Download finished. Check your selected folder.")
            else:
                self.finish(False, "No media was downloaded. The post may be private or unavailable.")
        except Exception as exc:
            msg = str(exc).splitlines()[0][:220]
            self.finish(False, "Download failed: " + msg)

    def finish(self, success, message):
        def update():
            self.progress.stop()
            self.status_var.set(message)
            if success:
                messagebox.showinfo("Complete", message)
            else:
                messagebox.showerror("Download error", message + "\n\nCheck your URL, internet connection and access permissions.")
        self.root.after(0, update)

if __name__ == "__main__":
    root = tk.Tk()
    app = DownloaderApp(root)
    root.mainloop()
