# Git Guide (for the team)

If you guys are not familiar with GitHub at all, I would highly recommend watching a few YouTube videos and setting it up that way.

It's going to be much easier to understand what you're doing if you're following a video tutorial.

I'll link some videos on how to download git on Windows and Mac. If you're using Linux like me, learn how to do it yourself.

## 1. Installation

Videos:
- Windows: https://youtu.be/wDRoduig_98
- Mac: https://www.youtube.com/watch?v=R9Efdq3Fj-A

If you'd rather not watch the videos:
- Windows: Download Git from https://git-scm.com/downloads and run the installer. Use default options in the installer.
- Mac: Open Terminal and run `xcode-select --install`.

## 2. Cloning the Repository

After being done with the installation, you will need to "download" the repository to your computer. This is how you will be able to program and make changes to the code. This process is called "cloning" the repository.

For our project, open Terminal on Mac or Command Line on Windows and type in:

```bash
# This will download the repository in your Desktop folder
cd Desktop
git clone https://github.com/mrtonguelicker/RatInTheWalls
```

This downloads the whole project to your folder. You only need to do the cloning once.

## 3. Configuring Your Account

You will now need to "sign in" to your GitHub account. These commands should work on both Windows and Mac, but if for whatever reason they do not, look it up on YouTube.

If you still cannot figure it out, you can always ask me for help.

```bash
git config --global user.name "insert_your_username"
git config --global user.email "your@email.com" # the email you created your GitHub account with
```

## How to Work

Every time you sit down to code, follow this:

1. After having the repository cloned, the first step every day is to do a `git pull`. This is to pull in any changes made by other people first before you start working.

2. We will be working with branches in this project. Branches are essentially work-in-progress copies of the code. Never code on the main branch directly. This is to have a protected copy of working code that no one can mess with, especially in the early stages of making this project when we'll be changing things constantly.

3. Use `git checkout -b whatever-branch-name` to create a branch that you can work and test things in. Please use meaningful names so that others are able to understand what the branch is meant for without reading all the code. Try to keep the name one to two words separated by a "-".

4. When you create new files in a branch, they won't automatically be uploaded to GitHub. Add them by using `git add .` to add all the files in your folder to be uploaded.

5. Use `git commit` to save checkpoints for your code: `git commit -m "message about changes"`. Think of these as save points that you can always load back no matter how many changes you make after this. Keep the commit messages meaningful (don't do something generic like "new changes").

6. When you're ready to upload code to your GitHub branch, use `git push origin your-branch-name`. **Remember:** this always uploads your latest save, **not** what you have on your computer, so make sure to commit before pushing.

## How to Merge (Pull Requests)

1. After pushing your branch, go to our repo on GitHub. You should see a banner saying your branch had recent pushes with a "Compare & pull request" button. Click it.

2. Make sure the base branch is `main` and the compare branch is yours.

3. Add a short title and description of what you did, then click "Create pull request".

4. Your PR needs 2 approvals before it can merge. Do not approve your own PR. Actually read the code when reviewing someone else's.

5. If changes are requested, push fixes to the same branch. The PR updates automatically.

6. Once approved, click "Merge pull request" and then "Confirm merge".

7. After merging, you can delete the branch on GitHub (it'll offer a button). Then locally:
```bash
git checkout main
git pull
```

## Common Problems

**"Your branch is behind main"**: This means someone merged before you. Run:
```bash
git checkout main
git pull
git checkout your-branch-name
git merge main
```
Fix any conflicts if they come up, then commit and push again.

**"Permission denied" on push**: Make sure you're pushing to your own branch, not main. If it still doesn't work, check that your GitHub account has access to the repo and that you're logged into git with the correct account.

**"Merge conflict"**: This means two people changed the same lines. Open the file, look for the `<<<<<<<` and `>>>>>>>` markers, pick which version to keep, remove the markers, then commit.

**Accidentally committed to main**: Run:
```bash
git log  # find the commit hash before yours
git reset HEAD~1  # undo the last commit (keeps your files)
git checkout -b new-branch-name
git add .
git commit -m "your message"
git push origin new-branch-name
```