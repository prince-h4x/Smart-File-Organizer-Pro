

import customtkinter as ctk
from organizer import organize_folder


# Theme layout

ctk.set_appearance_mode("Dark")       # Light, Dark, System
ctk.set_default_color_theme("blue")   # blue, green, dark-blue


class SmartFileOrganizerApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        #! customable window settings for user 

        self.title("📂 Smart File Organizer Pro")

        self.geometry("1000x650")

        self.minsize(900, 600)

        # Configure Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.stats_labels = {}
        # UI
        self.create_widgets()


    def create_widgets(self):

     
        #~ Main Frame ~#
        

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        self.main_frame.grid(
            row=0,
            column=0,
            padx=25,
            pady=25,
            sticky="nsew"
        )

        self.main_frame.grid_columnconfigure(0, weight=1)

       
        #^ Title ^#
        

        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="📂 Smart File Organizer Pro",
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            )
        )

        self.title_label.pack(
            pady=(30, 5)
        )


        #* Subtitle *#
  

        self.subtitle = ctk.CTkLabel(
            self.main_frame,
            text="Organize your files automatically with one click",
            font=ctk.CTkFont(size=15)
        )

        self.subtitle.pack(
            pady=(0, 30)
        )
                
        # Folder Selection Card

        self.folder_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=12
        )

        self.folder_frame.pack(
            fill="x",
            padx=40,
            pady=15
        )


        self.folder_label = ctk.CTkLabel(
            self.folder_frame,
            text="Select Folder",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        self.folder_label.pack(
            anchor="w",
            padx=20,
            pady=(20,10)
        )


        self.folder_path = ctk.StringVar()


        self.folder_entry = ctk.CTkEntry(
            self.folder_frame,
            textvariable=self.folder_path,
            height=45,
            font=ctk.CTkFont(size=14),
            placeholder_text="Choose a folder..."
        )

        self.folder_entry.pack(
            fill="x",
            padx=20
        )


        self.button_frame = ctk.CTkFrame(
            self.folder_frame,
            fg_color="transparent"
        )

        self.button_frame.pack(
            fill="x",
            padx=20,
            pady=20
        )


        self.browse_button = ctk.CTkButton(
            self.button_frame,
            text="📂 Browse Folder",
            width=170,
            height=45,
            command=self.browse_folder
        )

        self.browse_button.pack(
            side="left"
        )


        self.organize_button = ctk.CTkButton(
            self.button_frame,
            text="🚀 Organize Files",
            width=170,
            height=45,
            command=self.organize_files
        )

        self.organize_button.pack(
            side="right"
        )
        


# Statistics Card


        self.stats_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=15
        )

        self.stats_frame.pack(
            fill="x",
            padx=40,
            pady=20
        )


        self.stats_title = ctk.CTkLabel(
            self.stats_frame,
            text="📊 Organization Statistics",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        self.stats_title.pack(
            pady=15
        )


        categories = [
            "Images",
            "Documents",
            "Videos",
            "Audio",
            "Archives",
            "Programming",
            "Others"
        ]


        for category in categories:

            label = ctk.CTkLabel(
                self.stats_frame,
                text=f"{category}: 0",
                font=ctk.CTkFont(
                    size=15
                )
            )

            label.pack(
                pady=3
            )

            self.stats_labels[category] = label
        
        # =========================
# Status Label
# =========================

        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="Status: Ready",
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            )
        )

        self.status_label.pack(
            pady=20
        )

        # Progress Bar 
        self.progress = ctk.CTkProgressBar(
            self.main_frame,
            width=800 
        )

        self.progress.pack(
            pady=(10, 20)
        )
        self.progress.set(0)

    def browse_folder(self):

        from tkinter import filedialog
        folder = filedialog.askdirectory()

        if folder:
            self.folder_path.set(folder)
    
    def organize_files(self):

        folder = self.folder_path.get()
        self.progress.set(0)

        if folder == "":
            self.status_label.configure(
                text="Status : Please select a folder first."
            )
            return 
        try : 

            total_files, statistics = organize_folder(folder)
            self.progress.set(1)
   
            if total_files == 0 :
                self.status_label.configure(
                    text = "Status : Folder is already organized"
                )
                return
            
            for category , count in statistics.items():
                self.stats_labels[category].configure(
                    text = f"{category}: {count}"
                )

            self.status_label.configure(
                text=f"Status: SUccessfully organized {total_files} file(s)✅"
            )
            return 
        

        except FileNotFoundError:
            self.status_label.configure(
                text="Status: Selected folder not found."

            )
        except PermissionError:
            self.status_label.configure(
                text="Status: Permission Denied."

            )

        except Exception as error : 
            self.status_label.configure(
                text=f"Status :{error}"
            )
        
def start_application():
    app = SmartFileOrganizerApp()
    app.mainloop()