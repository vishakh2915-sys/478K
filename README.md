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

After making a program change in VEXcode IQ, save or download the changed file to your computer. The uploader copies it into `programs/` using its filename, stages it, creates a Git commit with your comment, and pushes the commit to GitHub. A changed file with the same name updates the tracked program.

### macOS/Linux: set up a one-command uploader

On macOS, the default shell is usually Zsh, so add the function to `~/.zshrc`. If you use Bash, add it to `~/.bashrc` instead. Set `VEX_IQ_REPO` to the full path of your cloned repository (the example assumes it is `~/478K`):

```bash
cat >> ~/.zshrc <<'EOF'
export VEX_IQ_REPO="$HOME/478K"
vexupload() {
  if [ "$#" -lt 2 ]; then
    echo 'Usage: vexupload <downloaded-file> "change comment"' >&2
    return 2
  fi
  local file="$1"
  shift
  python3 "$VEX_IQ_REPO/scripts/update_project.py" "$file" --message "$*"
}
EOF
source ~/.zshrc
```

For Bash, replace `~/.zshrc` with `~/.bashrc` in both commands. If your repository is not at `~/478K`, update the `VEX_IQ_REPO` path in the function before loading it. Then upload a file with one command:

```bash
vexupload "$HOME/Downloads/drive_control.py" "Tune turn speed"
```

The first push may ask you to authenticate with GitHub. If the push is rejected because someone else pushed first, run `git -C "$VEX_IQ_REPO" pull --rebase` and retry the upload.

### Run the script directly

You can also call the uploader without setting up a shell function:

```bash
python3 scripts/update_project.py "/path/to/downloaded/program-file" --message "Describe the change"
```

For example, to choose a different repository-relative destination:

```bash
python3 scripts/update_project.py "$HOME/Downloads/driver.vex" --dest "programs/competition/driver.vex" --message "Add competition driver"
```

Python 3 and Git must be installed. The script locates the repository based on its own location, so you can run it from anywhere.

### Windows shortcut

From the repository directory, you can also use the included batch wrapper:

```bat
scripts\update_project.bat "C:\Users\Alex\Downloads\drive_control.py" --message "Tune turn speed"
```

The Python script is the primary uploader and works on Windows, macOS, and Linux.
