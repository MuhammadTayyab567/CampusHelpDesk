# CS-117 Open-Ended Lab: Campus Computer Lab Help Desk
Tayyab Mehmood, CMS 587923. All data is fictional.
Repository: https://github.com/MuhammadTayyab567/CampusHelpDesk

## 1. Design and why
- **Web page:** one page (`index.html` plus `style.css`) with a title, a description, support categories and steps to report a problem. A single static page is simple, runs with `python -m http.server`, and is easy to explain.
- **Records:** a cleaned CSV imported into SQLite (`devices.db`), so staff can answer questions with SQL.
- **Program:** `backup_estimator.py` uses a loop for file sizes, validation, and `if` statements for the fit check. The own feature is multiple backup copies.
- **Workflow:** one Git repository, with a feature branch and a Pull Request for the extra feature.

## 2. Browser evidence (200 and 404)
![200 requests](Screenshots/task1-200.png)
![404 request](Screenshots/task1-404.png)

The page and `style.css` returned **200** (success). I requested `missing-page.html` on purpose and got **404**. A 404 does not mean the server is down: a down server gives no response at all. A 404 is an answer from a working server saying it has nothing at that path.

## 3. Data cleaning and SQL
**Decisions:**
- Removed the extra spaces around " desktop " (D202).
- Used one capitalization style (Laptop, Desktop, Printer, Active, Repair, Spare) so grouping and searching work.
- D203 appeared twice and the repeat had no status. I kept the first row (Repair) and removed the duplicate, which also fixed the missing value. Result: 6 devices.

| Question (`queries.sql`) | Result |
|---|---|
| Which devices need repair? | D203 (Printer, Lab A) and D206 (Desktop, Bilal) |
| How many devices of each type? | Desktop 2, Laptop 2, Printer 1, Router 1 |
| Who has an active laptop? | D201 (Ali) and D204 (Hina) |

![Q1](Screenshots/task2-q1.png)
![Q2](Screenshots/task2-q2.png)
![Q3](Screenshots/task2-q3.png)

## 4. Program test cases
| Test | Input | Predicted | Actual |
|---|---|---|---|
| Normal | 2 files (500, 1500 MB), 5 GB, 100 Mbps | 1.95 GB, 160.0 s, fits, 3.05 GB left | Matched |
| Invalid | 0 files then 1; size -5 then 100; 1 GB; 10 Mbps | 0 and -5 rejected; 0.1 GB, 80.0 s, fits, 0.9 GB left | Matched |
| Feature | 2 files (500, 1500 MB), 5 GB, 100 Mbps, 3 copies | 1.95 GB per copy, 5.86 GB total, 480.0 s, does not fit, 0.86 GB short | Matched |

![Normal](Screenshots/task3-normal.png)
![Invalid](Screenshots/task3-invalid.png)
![Feature](Screenshots/task4-feature-test.png)

**Git evidence:** The own feature (multiple backup copies) was developed on the branch `feature/backup-copies`, and merged with Pull Request #1: https://github.com/MuhammadTayyab567/CampusHelpDesk/pull/1
Classmate comment (Abdullah-Ahmad772): "very good."
The repository has a README, a .gitignore, and more than three meaningful commits.

![PR, comment and merge](Screenshots/task4-merged.png)
![Git history](Screenshots/task4-log.png)

## 5. Cloud and virtual machine plan
| What | Where | Service model |
|---|---|---|
| Daily records, help desk page, estimator | Local lab computer (fast, works offline, staff control it) | None |
| Backup copy of the records | Google Drive (off-site copy with version history) | SaaS |
| Code and history | GitHub | SaaS |
| Trying Linux tools safely | Ubuntu virtual machine on a lab computer (isolated from the host) | None (runs locally) |
| Optional remote Linux server | Rented cloud server | IaaS |

A fictional file (`devices_clean.csv`) was shared view-only with a second account that I own. It could open the file but not edit it. After I removed access, the file disappeared for that account.

![Shared](Screenshots/task5-shared.png)
![Removed](Screenshots/task5-removed.png)

| Risk | Mitigation |
|---|---|
| Oversharing a file | Share with named people only, view-only first, remove access after use |
| Account compromise | Strong unique passwords and two-step verification |
| Losing the only copy | Keep a local copy and a cloud copy, and use version history |

## 6. Problem faced
My feature commit landed on `main` because the feature branch was never created, so the push to `feature/backup-copies` failed. I created the branch at that commit, pushed it, and moved `main` back to match GitHub. Next time I will run `git branch` before editing to check which branch I am on.

## 7. Optional challenge: the help desk page does not open on a classmate's computer
Check in this order:
1. **Connection:** are both computers on the same network? Ping the server computer.
2. **IP address:** the classmate must not use `localhost`, because it always means the computer they are using. Use the server computer's IP (find it with `ipconfig`), for example `http://192.168.x.x:8000`.
3. **Server:** is `python -m http.server 8000` still running, and does the firewall allow port 8000?
4. **HTTP status:** if a response comes back, read the code: 200 works, 404 means a wrong path, and no response means a connection or server problem.