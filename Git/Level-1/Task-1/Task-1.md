The Nautilus development team has provided requirements to the DevOps team for a new application development project, specifically requesting the establishment of a Git repository. Follow the instructions below to create the Git repository on the Storage server in the Stratos DC:



Utilize yum to install the git package on the Storage Server (hostname ststor01).


Create a bare repository named /opt/apps.git (ensure exact name usage). Any owner is fine: root (created with sudo) or natasha.

![alt text](image.png)

![alt text](image-1.png)

The **`--bare` option creates a Git repository without a working tree**, meaning it stores only the version history and Git metadata rather than editable project files.

### Standard vs. Bare Repositories

| Feature | Standard Repository (`git init`) | Bare Repository (`git init --bare`) |
| :--- | :--- | :--- |
| **Working Directory** | Yes (contains checked-out source files) | No (no editable source files) |
| **Git Metadata** | Stored inside a hidden `.git/` folder | Stored directly in the root of the repo folder |
| **Primary Purpose** | Local development (editing, staging, committing) | Central remote server (pushing and pulling) |
| **Direct Commits** | Allowed | Not possible |

### Why Servers Use `--bare`

* **Prevents File Conflicts:** If a remote repository had a working tree, someone pushing changes to a checked-out branch would overwrite or conflict with the files sitting on the server's disk.
* **Saves Disk Space:** Because there is no checked-out copy of the code, the server avoids storing duplicate copies of every file.
* **Convention:** Bare repository directories are typically named with a `.git` suffix (like `beta.git`) to indicate they are central remotes rather than active project folders.
