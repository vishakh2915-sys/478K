# 478K VEX IQ Robot Code

This repository tracks the VEX IQ robot programs for team 478K. The `programs/` directory is the default place for uploaded project files.

## Install Git on macOS

The simplest option is Apple's Command Line Tools, which include Git. Open Terminal and run:

```bash
xcode-select --install
```

A dialog will appear; choose **Install** and follow the prompts. When installation is complete, verify Git is available:

```bash
git --version
```

If you already use Homebrew, you can instead install Git with:

```bash
brew install git
```

## Clone the repository

Install [Git](https://git-scm.com/downloads), then open a terminal (or Git Bash on Windows) and run:

```bash
git clone https://github.com/vishakh2915-sys/478K.git
cd 478K
```

If you have permission to push to this repository, make sure Git is configured with your name and email and that you have authenticated with GitHub. See [GitHub's Git setup guide](https://docs.github.com/en/get-started/git-basics/set-up-git) if needed.

## Add or update a program

After making a program change in VEXcode IQ, save or download the changed file to your computer. From the repository directory, run the uploader and provide a short change comment:

```bash
python scripts/update_project.py "/path/to/downloaded/program-file" --message "Describe the change"
```

For example:

```bash
python scripts/update_project.py "C:\\Users\\Alex\\Downloads\\drive_control.py" --message "Tune turn speed"
```

The script copies the file into `programs/` using its filename, stages it, creates a Git commit with your comment, and pushes the commit to GitHub. Running it again with a changed file of the same name updates that tracked program. If you want to use another repository-relative destination, pass `--dest`, for example:

```bash
python scripts/update_project.py "~/Downloads/driver.vex" --dest "programs/competition/driver.vex" --message "Add competition driver"
```

Python 3 and Git must be installed. Run the command from anywhere after cloning; the script locates the repository based on its own location. The first push may ask you to authenticate with GitHub. If the push is rejected because someone else pushed first, run `git pull --rebase` in the repository and then run the uploader again.

### Windows shortcut

From the repository directory, you can also use the included batch wrapper:

```bat
scripts\update_project.bat "C:\Users\Alex\Downloads\drive_control.py" --message "Tune turn speed"
```

The Python script is the primary uploader and works on Windows, macOS, and Linux.
