# How to Run Patina on Your Computer


> Created: 2026-03-12 | Last updated: 2026-03-29 | v1.0.7.5

> **pa · ti · na** — a warmth and richness of character that develops through use, care, and the passage of time.

This guide assumes you have never used a terminal, installed developer tools, or done
anything like this before. Every step is spelled out — with examples of exactly what
you'll see on screen so you always know you're on the right track.

You will be up and running in about 10 minutes.

---

## What You Need

- A Mac or Windows computer (these instructions cover both)
- An internet connection (for one-time setup only — Patina itself is fully offline)

That's it. No accounts to create, no passwords, no cloud services.

---

## Step 1: Download Patina

1. Click this link: **[Download ZIP](https://github.com/shiva-harris/patina/archive/refs/heads/main.zip)**

   (If that doesn't work, go to **https://github.com/shiva-harris/patina**, click the
   green **Code** button near the top right, then click **Download ZIP**.)

2. A file called `patina-main.zip` will download to your Downloads folder.

3. Unzip it:

   **Mac:** Double-click the ZIP file. A folder called `patina-main` will appear.

   **Windows:** Right-click the ZIP file → **Extract All...** → click **Extract**.

4. Move the folder somewhere convenient — your **Desktop** is fine.

> **Remember where this folder is.** You'll need it in Step 4.

---

## Step 2: Install Node.js

Node.js is the engine that runs Patina. You only need to install it once.

1. Go to: **https://nodejs.org**
2. You'll see two big green download buttons. Click the one that says **LTS**
   (that stands for Long Term Support — it's the stable, recommended version).
3. A file will download. Open it and follow the installer:

   **Mac:** Double-click the `.pkg` file. Click **Continue** through each screen,
   then **Install**. It will ask for your password (the one you use to log into your
   Mac) — this is normal, it needs permission to install.

   **Windows:** Double-click the `.msi` file. Click **Next** through each screen.
   Leave all checkboxes at their defaults. Click **Install**. It may ask for
   administrator permission — click **Yes**.

4. When the installer says it's done, click **Close** (Mac) or **Finish** (Windows).

> **That's it for installing things.** Node.js is the only thing you need to install.
> Everything else Patina needs will be handled automatically in the next steps.

---

## Step 3: Open a Terminal

A terminal is a text window where you type commands. It looks intimidating at first,
but you'll only need to type three short things — and we'll show you exactly what
to expect each time.

**Mac:**
- Press **Cmd + Space** (opens Spotlight search)
- Type **Terminal** and press **Enter**
- A window will open with a blinking cursor — that's your terminal

You'll see something like this:

```
yourname@Your-Mac ~ %
```

That `%` (or `$`) is your prompt — it means the terminal is ready and waiting for
your command.

**Windows:**
- Press the **Windows key** on your keyboard
- Type **PowerShell** and click **Windows PowerShell** when it appears
- A blue window will open with a blinking cursor — that's your terminal

You'll see something like this:

```
PS C:\Users\yourname>
```

That `>` is your prompt — same idea, it's ready for your command.

> **Tip:** You can make the text bigger if it's hard to read.
> Mac: **Cmd + Plus**. Windows: **Ctrl + Plus**.

---

## Step 4: Navigate to the Folder

You need to tell the terminal where the Patina folder is. `cd` stands for
"change directory" — it's one of the most common terminal commands there is.

**Mac — the easy way:** Type `cd ` (with a space after it), then drag the `patina-main`
folder from Finder directly into the Terminal window. It will paste the path for you.
Press **Enter**.

**Windows — the easy way:** Type `cd ` (with a space after it), then:
- Open File Explorer and navigate to the `patina-main` folder
- Click the address bar at the top (it will highlight the path)
- Copy it (**Ctrl + C**)
- Go back to PowerShell, right-click to paste, and press **Enter**

Here's what it looks like when it works:

**Mac:**
```
yourname@Your-Mac ~ % cd /Users/yourname/Desktop/patina-main
yourname@Your-Mac patina-main %
```

**Windows:**
```
PS C:\Users\yourname> cd C:\Users\yourname\Desktop\patina-main
PS C:\Users\yourname\Desktop\patina-main>
```

See how the prompt changed to show `patina-main`? That means you're in the right
place. If you see an error like "no such file or directory," double-check the path
and try again.

---

## Step 5: Install Dependencies

`npm` is the package manager that comes with Node.js — it downloads the libraries
Patina needs.

Type this and press **Enter**:

```
npm install
```

You'll see a wall of text scrolling by. This is totally normal — it's downloading
about 200 packages that Patina depends on. Here's roughly what it looks like:

**Mac:**
```
yourname@Your-Mac patina-main % npm install

added 243 packages, and audited 244 packages in 34s

40 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
yourname@Your-Mac patina-main %
```

**Windows:**
```
PS C:\Users\yourname\Desktop\patina-main> npm install

added 243 packages, and audited 244 packages in 34s

40 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
PS C:\Users\yourname\Desktop\patina-main>
```

The exact numbers may differ — that's fine. What matters is that you see `added ... packages`
at the end and your prompt comes back with no red error text. You might see some yellow
`WARN` lines — those are fine, ignore them.

> **You only need to do this once.** Next time you want to run Patina, skip
> this step and go straight to Step 6.

---

## Step 6: Start Patina

This is the big one. Type this and press **Enter**:

```
npm run dev
```

After a second or two, you'll see this:

**Mac:**
```
yourname@Your-Mac patina-main % npm run dev

  VITE v6.0.7  ready in 487 ms

  ➜  Local:   http://localhost:5173/patina/
  ➜  Network: http://192.168.1.42:5173/patina/
  ➜  press h + enter to show help
```

**Windows:**
```
PS C:\Users\yourname\Desktop\patina-main> npm run dev

  VITE v6.0.7  ready in 487 ms

  ➜  Local:   http://localhost:5173/patina/
  ➜  Network: http://192.168.1.42:5173/patina/
  ➜  press h + enter to show help
```

That `VITE ... ready` message means your local development server is running.

**Your browser should open automatically.** If it doesn't, open your browser yourself
and go to:

**http://localhost:5173/patina/**

You should see Patina.

> **What's `localhost`?** It just means "this computer." Patina isn't on the
> internet — it's running entirely on your machine.

---

## Step 7: When You're Done

To stop the server, go back to your terminal and press **Ctrl + C** (on both Mac
and Windows). You'll see the prompt come back:

**Mac:**
```
  ➜  Local:   http://localhost:5173/patina/
^C
yourname@Your-Mac patina-main %
```

**Windows:**
```
  ➜  Local:   http://localhost:5173/patina/
Terminate batch job (Y/N)? Y
PS C:\Users\yourname\Desktop\patina-main>
```

That's it — the server is stopped. The page in your browser will stop working, which
is expected. It only works while the terminal command is running.

To close the terminal, just close the window. You're done for the day.

---

## Running It Again Later

Next time, you only need three commands — and you already know all of them:

1. Open a terminal (Step 3)
2. `cd` to the folder (Step 4)
3. `npm run dev` (Step 6)

```
yourname@Your-Mac ~ % cd /Users/yourname/Desktop/patina-main
yourname@Your-Mac patina-main % npm run dev

  VITE v6.0.7  ready in 487 ms

  ➜  Local:   http://localhost:5173/patina/
```

That's it. Three commands and you're up. No need to install Node.js or run `npm install`
again (unless you download a new version — in that case, run `npm install` once on
the new folder).

---

## Updating to the Latest Version

If someone tells you Patina has been updated:

1. Download a fresh ZIP (same link as Step 1):
   **[Download ZIP](https://github.com/shiva-harris/patina/archive/refs/heads/main.zip)**
2. Unzip it and replace your old `patina-main` folder (or put it next to it)
3. Open a terminal, `cd` to the **new** folder, and run `npm install` once
4. Then `npm run dev` as usual

---

## Troubleshooting

### "npm: command not found" or "'npm' is not recognized"

Node.js didn't install correctly, or your terminal was open during installation.
**Fix:** Close your terminal completely, reopen it, and try again. If that doesn't
work, go back to Step 2 and reinstall Node.js.

You can verify Node.js is installed by typing:

```
node --version
```

If it's working, you'll see a version number:

```
v22.14.0
```

(Your version number may be different — any number is fine. If you see an error
instead, Node.js needs to be reinstalled.)

### "Permission denied" or "EACCES" errors (Mac)

Some commands need administrator permission on your Mac. When this happens, you can
use `sudo` — it's a built-in way to say "run this as an administrator."

Put `sudo` in front of the command that failed:

```
yourname@Your-Mac patina-main % npm install
npm ERR! EACCES: permission denied

yourname@Your-Mac patina-main % sudo npm install
Password:
```

Your Mac will ask for your password. **When you type it, nothing will appear on
screen** — no dots, no asterisks, nothing. That's normal and intentional (it's a
security feature so nobody can see how long your password is). Just type your
password and press **Enter**.

If it worked, you'll see the normal `added ... packages` output. If you get
"incorrect password," try again carefully — remember, you can't see what you're
typing.

> **When do you need sudo?** Only when a command fails with "permission denied" or
> "EACCES." Don't use it by default — try the command normally first.

**If your computer is locked down by IT and sudo doesn't work either:**
You'll need your IT department to install Node.js for you. Send them this:

> *"Can you install Node.js LTS on my machine? It's from https://nodejs.org — I need
> it to run Patina locally. It doesn't need network access or any special permissions
> after installation."*

### The page is blank or shows an error

Make sure the terminal still shows the `VITE` message and the Local URL. If the
terminal shows an error, try:

```
npm install
npm run dev
```

### "Port 5173 is already in use"

Something else is using that port. Either close the other terminal/app using it, or
press **Ctrl + C** and restart with:

```
npm run dev -- --port 3000
```

Then open **http://localhost:3000/patina/** instead.

### The fonts look wrong

Patina loads fonts from Google Fonts over the internet. If you're offline or
behind a strict firewall, fonts will fall back to your system defaults. The layout
will still work — it just won't look as polished.

### Nothing is working and you're frustrated

Close everything. Restart your computer. Open a fresh terminal and start from Step 4.
A restart fixes most mysterious issues.

---

## Want to Explore the Code?

You don't need to — Patina works out of the box. But if you're curious:

- **[CLAUDE.md](CLAUDE.md)** — Project overview, architecture, and conventions
- **[USER-GUIDE.md](USER-GUIDE.md)** — Every feature, setting, and workflow explained
- **[DEV-GUIDE.md](docs/engineering/DEV-GUIDE.md)** — Component registry, data layer, hooks, and design system
- **[CONTROL-PANEL.md](CONTROL-PANEL.md)** — Complete settings reference with defaults and value ranges
- **[ARCHITECTURE.md](docs/engineering/ARCHITECTURE.md)** — Technical architecture deep-dive
- **[CHANGELOG.md](CHANGELOG.md)** — Full version history with what changed and why
- **[BUSINESS-RULES.md](docs/reference/BUSINESS-RULES.md)** — 37 sections of real WSI checkout business rules
- **[GLOSSARY.md](docs/reference/GLOSSARY.md)** — ~130 checkout terms and acronyms

If you want to understand how delivery grouping, brand theming, or the flyout system works — it's written down.

---

## What This Does NOT Do

- **No sign-ups or accounts.** Everything runs locally on your computer.
- **No data leaves your machine.** Patina is entirely offline after setup.
- **No real transactions.** Credit card forms, orders, and checkout are all simulated.
- **No permanent changes to your computer.** See below for how to cleanly remove
  everything if you want to.

---

## Uninstalling Everything

If you're done with Patina and want to remove it completely:

### 1. Delete the Patina folder

Just drag the `patina-main` folder to the Trash (Mac) or Recycle Bin (Windows).

### 2. Uninstall Node.js (optional)

Node.js is a general-purpose tool and won't hurt anything if you leave it installed.
But if you want it gone:

**Mac:**
1. Open **Finder**
2. In the menu bar, click **Go** → **Go to Folder...**
3. Paste this path and press Enter: `/usr/local/bin`
4. Find and delete the files named `node` and `npm` (drag them to Trash — it may
   ask for your password)
5. Empty the Trash

Or if you're comfortable with the terminal:

```
sudo rm -rf /usr/local/bin/node /usr/local/bin/npm /usr/local/lib/node_modules /usr/local/include/node
```

(It will ask for your password — remember, nothing appears as you type. That's normal.)

If your Mac won't let you delete those files even with `sudo`, it's fine — Node.js
is harmless and takes up very little space. Just leave it.

**Windows:**
1. Open **Settings** (press **Windows key**, type **Settings**, press Enter)
2. Click **Apps** (or **Apps & features**)
3. Search for **Node.js**
4. Click it, then click **Uninstall**
5. Follow the prompts

If your Windows PC requires admin permission to uninstall, ask IT or just leave it —
Node.js won't cause any problems sitting there.

That's it — your computer is back to how it was before.
