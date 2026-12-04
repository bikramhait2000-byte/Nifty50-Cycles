# Nifty 50 Auto-Updating 2-Year Cycle Website (2026–2027)

A 100% free, zero-maintenance personal website that automatically fetches the latest **Nifty 50** daily close every trading day at **4:15 PM IST** (Mon–Fri) and updates your interactive **2026–2027 vs. 2022–2023 & 2018–2019** chart.

> **Why Yahoo Finance (`^NSEI`) instead of scraping Investing.com directly?**
> Investing.com blocks automated scripts and browser requests with Cloudflare. Yahoo Finance's `^NSEI` feed returns the exact same official NSE closing price reliably for free every day—and the site also includes an **Import Investing.com CSV** button if you ever want to drop in a fresh CSV manually.

## 5-Minute Free Setup (GitHub Pages + GitHub Actions)

1. **Create a free GitHub account** at [github.com](https://github.com) (if you don't already have one).
2. **Create a new Public repository** named `nifty50-cycle`.
3. **Upload all files from this ZIP** into the repository (make sure the folders `.github/workflows/`, `data/`, and `scripts/` stay intact).
4. **Enable GitHub Pages:**
   - Go to **Settings → Pages**.
   - Under **Build and deployment → Source**, choose **Deploy from a branch**.
   - Select branch `main` and folder `/ (root)`, then click **Save**.
5. **Enable Auto-Update Permissions:**
   - Go to **Settings → Actions → General → Workflow permissions**.
   - Select **Read and write permissions**, then click **Save**.
6. **Test it once right now:**
   - Go to the **Actions** tab → click **Daily Nifty 50 Auto-Update** → click **Run workflow**.
7. **Open your live website:**
   - Visit `https://<your-github-username>.github.io/nifty50-cycle/`
   - On your phone, tap **Share / Menu → Add to Home Screen** so you can open your updated chart with a single tap every evening after 4:15 PM IST!
