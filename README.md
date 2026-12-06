# AAU Developer Hub

AAU Developer Hub is a shared project for seven university students learning full-stack web development. We use the site to practice writing HTML and CSS, explain what we learn, and review each other's changes through GitHub.

## Learning roadmap

1. **Web fundamentals.** Learn how the Internet, web addresses, HTTP, and APIs work. Practice the Git and GitHub workflow.
2. **Frontend development.** Build accessible pages with HTML and CSS, add interactivity with JavaScript, and learn to build interfaces with React.
3. **Backend development.** Run JavaScript on the server with Node.js, build APIs with Express, and store data with MongoDB.
4. **Full-stack integration.** Connect a React interface to an Express API and a MongoDB database. Practice tracing a request across the application.

During Session 01, the site and all lesson pages use HTML and CSS. The seven lesson pages are student assignments and will appear as their pull requests are merged.

## Run the site locally

1. Install [Git](https://git-scm.com/install/) if you need it.
2. Open a terminal and run:

   ```sh
   git clone https://github.com/ibrahim97zak/aau-developer-hub.git
   cd aau-developer-hub
   ```

3. In your file explorer, open `index.html` in a browser. Open the folder in your editor to work on the site. Save your changes and refresh the browser to see them.

The site needs no build step or package installation. You can resize your browser window to check the desktop and mobile layouts.

## Repository structure

| Path | Purpose |
| --- | --- |
| `index.html` and `style.css` | Course homepage and its styles |
| `lessons/` | One folder per lesson, with its own `index.html` and `style.css` once contributed |
| `assets/` | Shared files such as images, when needed |
| `CONTRIBUTING.md` | Git and GitHub instructions for students |
| `AI_POLICY.md` | Rules for independent work during fundamentals |
| `.github/` | Pull request and issue templates and the repository's review owner |

## Assignments and contributions

After every session, the instructor assigns one GitHub issue to each student. Find your issue in the repository's [Issues tab](https://github.com/ibrahim97zak/aau-developer-hub/issues). It explains the task, which files you may change, what your work should include, and how to submit it.

Read the [contribution guide](CONTRIBUTING.md) and [AI policy](AI_POLICY.md) before starting. Work on a feature branch and submit a pull request targeting `main`. The instructor reviews the work and authorizes merging.
