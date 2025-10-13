import tkinter as tk
from tkinter import simpledialog, messagebox

class MultiPCOS:
    def __init__(self, root):
        self.root = root
        self.root.title("MultiPC OS - Démo avec Explorateur")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")

        self.environnements = {
            "PC1": {
                "apps": ["Bloc-notes", "Explorateur", "Terminal"],
                "docs": {"doc1.txt": "Ceci est le contenu de doc1."}
            }
        }
        self.current_env = "PC1"

        # Titre principal
        self.label = tk.Label(root, text="💻 MultiPC OS - Intégration de plusieurs PC virtuels",
                              font=("Arial", 12, "bold"), pady=10, bg="#f0f0f0")
        self.label.pack()

        # Frame boutons PC
        self.frame_pcs = tk.Frame(root, bg="#f0f0f0")
        self.frame_pcs.pack(pady=10)

        # Frame contenu actif
        self.frame_content = tk.Frame(root, relief="sunken", bd=2, width=700, height=350, bg="#ffffff")
        self.frame_content.pack(pady=10, fill="both", expand=True)

        # Frame gestion environnements
        self.frame_manage = tk.Frame(root, bg="#f0f0f0")
        self.frame_manage.pack(pady=10)

        self.update_pc_buttons()
        self.show_content(self.current_env)

    # --- Boutons PC avec couleur dynamique ---
    def update_pc_buttons(self):
        for widget in self.frame_pcs.winfo_children():
            widget.destroy()

        for pc in self.environnements:
            btn_bg = "lightblue" if pc == self.current_env else "#d9d9d9"
            btn = tk.Button(self.frame_pcs, text=f"Démarrer {pc}", width=15, height=2,
                            bg=btn_bg, relief="raised", command=lambda p=pc: self.switch_pc(p))
            btn.pack(side="left", padx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#add8e6"))
            btn.bind("<Leave>", lambda e, b=btn, pc_name=pc: b.configure(bg="lightblue" if pc_name==self.current_env else "#d9d9d9"))

        # Boutons gestion
        for widget in self.frame_manage.winfo_children():
            widget.destroy()

        self.create_button(self.frame_manage, "➕ Créer un PC", self.create_pc, "#90ee90")
        self.create_button(self.frame_manage, "🗑️ Supprimer un PC", self.delete_pc, "#ff6347")
        self.create_button(self.frame_manage, "✏️ Renommer le PC", self.rename_pc, "#fff176")

    def create_button(self, parent, text, command, color):
        btn = tk.Button(parent, text=text, command=command, bg=color, relief="raised")
        btn.pack(side="left", padx=5)
        btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="grey"))
        btn.bind("<Leave>", lambda e, b=btn, c=color: b.configure(bg=c))
        return btn

    # --- Changement de PC ---
    def switch_pc(self, pc_name):
        self.current_env = pc_name
        self.update_pc_buttons()
        self.show_content(pc_name)

    # --- Gestion PC ---
    def create_pc(self):
        name = simpledialog.askstring("Créer un environnement", "Nom du nouveau PC :")
        if name and name not in self.environnements:
            self.environnements[name] = {"apps": ["Bloc-notes", "Navigateur"], "docs": {}}
            self.update_pc_buttons()
        elif name in self.environnements:
            messagebox.showerror("Erreur", "Ce PC existe déjà.")

    def delete_pc(self):
        if len(self.environnements) == 1:
            messagebox.showwarning("Impossible", "Il doit rester au moins un environnement.")
            return
        confirm = messagebox.askyesno("Supprimer", f"Voulez-vous supprimer {self.current_env} ?")
        if confirm:
            del self.environnements[self.current_env]
            self.current_env = list(self.environnements.keys())[0]
            self.update_pc_buttons()
            self.show_content(self.current_env)

    def rename_pc(self):
        new_name = simpledialog.askstring("Renommer PC", f"Nom actuel : {self.current_env}\nNouveau nom :")
        if new_name and new_name not in self.environnements:
            self.environnements[new_name] = self.environnements.pop(self.current_env)
            self.current_env = new_name
            self.update_pc_buttons()
            self.show_content(new_name)
        elif new_name in self.environnements:
            messagebox.showerror("Erreur", "Un PC avec ce nom existe déjà.")

    # --- Affichage contenu ---
    def show_content(self, pc_name):
        for widget in self.frame_content.winfo_children():
            widget.destroy()

        env = self.environnements[pc_name]

        tk.Label(self.frame_content, text=f"📂 Contenu de {pc_name}", font=("Arial", 12, "bold"), bg="#ffffff").pack(pady=5)

        # Applications
        tk.Label(self.frame_content, text="Applications :", font=("Arial", 10, "underline"), bg="#ffffff").pack()
        frame_apps = tk.Frame(self.frame_content, bg="#ffffff")
        frame_apps.pack(pady=2)
        for app in env["apps"]:
            self.create_item(frame_apps, f"⚙️ {app}", lambda a=app: self.delete_app(a),
                             lambda a=app: self.rename_app(a), "#d1f7c4")

        tk.Button(self.frame_content, text="➕ Ajouter une application", command=self.add_app, bg="#90ee90").pack(pady=5)

        # Documents
        tk.Label(self.frame_content, text="Documents :", font=("Arial", 10, "underline"), bg="#ffffff").pack()
        frame_docs = tk.Frame(self.frame_content, bg="#ffffff")
        frame_docs.pack(pady=2)
        for doc_name, content in env["docs"].items():
            self.create_item(frame_docs, f"📄 {doc_name}", lambda n=doc_name: self.delete_file(n),
                             lambda n=doc_name: self.rename_file(n), "#add8e6", open_func=lambda n=doc_name: self.open_file(n))

        tk.Button(self.frame_content, text="➕ Ajouter un fichier", command=self.add_file, bg="#90ee90").pack(pady=5)

    # --- Création item avec boutons ---
    def create_item(self, parent, text, delete_cmd, rename_cmd, color, open_func=None):
        frame = tk.Frame(parent, bg=color)
        frame.pack(fill="x", pady=2)
        lbl = tk.Label(frame, text=text, bg=color)
        lbl.pack(side="left")
        if open_func:
            self.add_hover_button(frame, "📖 Ouvrir", open_func)
        self.add_hover_button(frame, "❌ Supprimer", delete_cmd)
        self.add_hover_button(frame, "✏️ Renommer", rename_cmd)

    def add_hover_button(self, parent, text, command):
        btn = tk.Button(parent, text=text, command=command, relief="raised")
        btn.pack(side="right", padx=2)
        btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="grey"))
        btn.bind("<Leave>", lambda e, b=btn: b.configure(bg="#f0f0f0"))

    # --- Applications ---
    def add_app(self):
        name = simpledialog.askstring("Nouvelle application", "Nom de l'application :")
        if name:
            if name in self.environnements[self.current_env]["apps"]:
                messagebox.showerror("Erreur", "Cette application existe déjà.")
            else:
                self.environnements[self.current_env]["apps"].append(name)
                self.show_content(self.current_env)

    def delete_app(self, name):
        self.environnements[self.current_env]["apps"].remove(name)
        self.show_content(self.current_env)

    def rename_app(self, old_name):
        new_name = simpledialog.askstring("Renommer application", f"Nom actuel : {old_name}\nNouveau nom :")
        if new_name and new_name not in self.environnements[self.current_env]["apps"]:
            index = self.environnements[self.current_env]["apps"].index(old_name)
            self.environnements[self.current_env]["apps"][index] = new_name
            self.show_content(self.current_env)
        elif new_name in self.environnements[self.current_env]["apps"]:
            messagebox.showerror("Erreur", "Cette application existe déjà.")

    # --- Fichiers ---
    def add_file(self):
        name = simpledialog.askstring("Nouveau fichier", "Nom du fichier :")
        if name:
            content = simpledialog.askstring("Contenu du fichier", f"Écrivez le contenu de {name} :")
            self.environnements[self.current_env]["docs"][name] = content or ""
            self.show_content(self.current_env)

    def delete_file(self, name):
        del self.environnements[self.current_env]["docs"][name]
        self.show_content(self.current_env)

    def rename_file(self, old_name):
        new_name = simpledialog.askstring("Renommer fichier", f"Nom actuel : {old_name}\nNouveau nom :")
        if new_name and new_name not in self.environnements[self.current_env]["docs"]:
            self.environnements[self.current_env]["docs"][new_name] = self.environnements[self.current_env]["docs"].pop(old_name)
            self.show_content(self.current_env)
        elif new_name in self.environnements[self.current_env]["docs"]:
            messagebox.showerror("Erreur", "Un fichier avec ce nom existe déjà.")

    def open_file(self, name):
        content = self.environnements[self.current_env]["docs"][name]
        messagebox.showinfo(f"Ouvrir {name}", f"Contenu :\n\n{content}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MultiPCOS(root)
    root.mainloop()