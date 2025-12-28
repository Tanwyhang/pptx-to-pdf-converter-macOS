import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
import threading
from converter import convert_pptx_to_pdf_mac, get_output_path

# Set appearance and theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class PPTXtoPDFApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("PPTX to PDF Pro Converter")
        self.geometry("700x500")
        self.files_to_convert = []

        # Configure layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Header Section
        self.header_label = ctk.CTkLabel(self, text="PPTX to PDF Batch Converter", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.sub_label = ctk.CTkLabel(self, text="Select PowerPoint files to convert them to PDF format instantly.", font=ctk.CTkFont(size=14))
        self.sub_label.grid(row=1, column=0, padx=20, pady=(0, 20))

        # Main Scrollable Frame for Files
        self.file_list_frame = ctk.CTkScrollableFrame(self, label_text="Selected Files")
        self.file_list_frame.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")

        # Control Buttons Frame
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.grid(row=3, column=0, padx=20, pady=20, sticky="ew")
        self.button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.select_button = ctk.CTkButton(self.button_frame, text="Select Files", command=self.select_files, height=40)
        self.select_button.grid(row=0, column=0, padx=10)

        self.convert_button = ctk.CTkButton(self.button_frame, text="Convert All", command=self.start_conversion, height=40, state="disabled")
        self.convert_button.grid(row=0, column=1, padx=10)

        self.clear_button = ctk.CTkButton(self.button_frame, text="Clear List", command=self.clear_files, height=40, fg_color="#E74C3C", hover_color="#C0392B")
        self.clear_button.grid(row=0, column=2, padx=10)

        # Progress Section
        self.progress_bar = ctk.CTkProgressBar(self, width=660)
        self.progress_bar.grid(row=4, column=0, padx=20, pady=(0, 10))
        self.progress_bar.set(0)

        self.status_label = ctk.CTkLabel(self, text="Ready", font=ctk.CTkFont(size=12))
        self.status_label.grid(row=5, column=0, padx=20, pady=(0, 20))

        self.file_labels = []

    def select_files(self):
        files = filedialog.askopenfilenames(
            title="Select PPTX files",
            filetypes=[("PowerPoint files", "*.pptx")]
        )
        if files:
            for f in files:
                if f not in self.files_to_convert:
                    self.files_to_convert.append(f)
            self.refresh_file_list()
            self.convert_button.configure(state="normal")
            self.status_label.configure(text=f"Selected {len(self.files_to_convert)} files")

    def clear_files(self):
        self.files_to_convert = []
        self.refresh_file_list()
        self.convert_button.configure(state="disabled")
        self.progress_bar.set(0)
        self.status_label.configure(text="Ready")

    def refresh_file_list(self):
        # Clear existing labels
        for label in self.file_labels:
            label.destroy()
        self.file_labels = []

        for i, file_path in enumerate(self.files_to_convert):
            filename = os.path.basename(file_path)
            lbl = ctk.CTkLabel(self.file_list_frame, text=f"{i+1}. {filename}", anchor="w")
            lbl.pack(fill="x", padx=10, pady=2)
            self.file_labels.append(lbl)

    def start_conversion(self):
        if not self.files_to_convert:
            return

        self.select_button.configure(state="disabled")
        self.clear_button.configure(state="disabled")
        self.convert_button.configure(state="disabled")
        
        # Start conversion in a separate thread
        thread = threading.Thread(target=self.process_conversion)
        thread.start()

    def process_conversion(self):
        total = len(self.files_to_convert)
        for i, pptx_path in enumerate(self.files_to_convert):
            filename = os.path.basename(pptx_path)
            self.status_label.configure(text=f"Converting ({i+1}/{total}): {filename}...")
            
            pdf_path = get_output_path(pptx_path)
            success, msg = convert_pptx_to_pdf_mac(pptx_path, pdf_path)
            
            if not success:
                self.after(0, lambda m=msg, f=filename: messagebox.showerror("Error", f"Failed to convert {f}:\n{m}"))
            
            # Update progress bar
            progress = (i + 1) / total
            self.progress_bar.set(progress)

        self.after(0, self.finish_conversion)

    def finish_conversion(self):
        self.status_label.configure(text="Conversion Complete!")
        messagebox.showinfo("Done", f"Successfully processed {len(self.files_to_convert)} files.\nPDFs are located in their respective source folders.")
        self.select_button.configure(state="normal")
        self.clear_button.configure(state="normal")
        self.convert_button.configure(state="normal")

if __name__ == "__main__":
    app = PPTXtoPDFApp()
    app.mainloop()
