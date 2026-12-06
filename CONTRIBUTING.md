# Contributing to AAU Developer Hub

Use the GitHub issue the instructor assigned you as your checklist. Work only in the files assigned in the issue. Ask the instructor before changing any other file, even to fix a problem you notice. Do not push directly to `main`. The instructor alone authorizes merging contributions.

## 1. Clone the repository

Accept the instructor's GitHub invitation so you can push your feature branch to the repository. Install Git if needed, then open a terminal and run:

```sh
git clone https://github.com/ibrahim97zak/aau-developer-hub.git
cd aau-developer-hub
```

Cloning downloads a local copy you can edit. If you already cloned the repository, open its folder and continue to the next step.

## 2. Create a feature branch

Start with the latest copy of `main`, then create a branch for your assignment. Replace `your-name` and `lesson-name` with your name and a short lesson name, using hyphens instead of spaces.

```sh
git switch main
git pull --ff-only origin main
git switch -c your-name/lesson-name
```

A branch gives you a place to make changes while the shared `main` branch stays available to everyone. Run `git status` to check which branch you are on before editing.

## 3. Check, commit, and push your work

Open your page in a browser, test it at desktop and mobile widths, and compare it with the acceptance criteria in your issue. Read the [AI policy](AI_POLICY.md) and be ready to demonstrate your work independently.

These commands use the Internet and Web folder as an example. Replace the paths with the files in your own assignment.

```sh
git status
git add lessons/internet-and-web/index.html lessons/internet-and-web/style.css
git diff --staged
git commit -m "Add Internet and Web lesson"
git push -u origin your-name/lesson-name
```

`git add` chooses the files for your next commit. `git commit` saves those changes with a message. `git push` uploads your branch to GitHub. If your issue asks for another file, such as an illustration, add its path too.

## 4. Open a pull request and link your issue

1. Open the repository on GitHub and select **Compare & pull request** for your branch. You can also choose **Pull requests → New pull request** and select the branch yourself.
2. Set **base** to `main` and **compare** to your feature branch.
3. Complete the pull request template. In **Related issue**, replace the placeholder with your issue number. For example, write `Closes #7` if your assigned issue is number 7. GitHub links the issue and closes it when the pull request is merged into `main`.
4. Add desktop and mobile screenshots and select **Create pull request**.

## 5. Respond to feedback

Open **Files changed** in your pull request and read the review comments. Ask for clarification in the comment thread when you need it. Make the requested changes on the same feature branch, test again, and run `git add` for the files you changed, `git commit -m "Address review feedback"`, and `git push`. The pull request updates automatically.

Reply to the review comments with what you changed and ask for another review. Wait for the instructor's approval before the contribution is merged.
