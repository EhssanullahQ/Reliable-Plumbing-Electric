# Reliable Plumbing & Electric Ltd

## Windows launch guide for GitHub and Vercel

GitHub stores the project history. Vercel takes the published files from GitHub and serves the website. The private ChatGPT website is a separate copy. Nothing you change there will automatically reach this repository.

### 1. Check the files

Right-click the downloaded ZIP in File Explorer and select **Extract All**. Open the extracted folder until you see these four items together.

| Item | Purpose |
| --- | --- |
| `public/` | The finished website. It contains `index.html`, 16 page folders, images, fonts, JavaScript, CSS and a 404 page. |
| `source/` | Optional Python tools for maintaining all the pages together. |
| `vercel.json` | Sets the framework and published directory and provides redirects and response headers. |
| `DEPLOYMENT.md` | These instructions. |

Keep these items together. The ZIP itself does not go in your repository. If you use File Explorer, choose **View → Show → File name extensions** so you can see the full file names. Do not rename or flatten the folders. The website needs an HTTP server for root-relative links such as `/style.css`. Double-clicking an HTML file on your PC can make it look broken.

### 2. Create the repository

1. Sign in to the GitHub account connected to Vercel. Open [New repository](https://github.com/new).
2. Choose the company account or an account the business can retain access to. Use `reliable-plumbing-electric` as the repository name. Select **Private**.
3. For this browser upload, enable **Add README** so the repository starts with a branch. Leave the Git ignore and licence options empty. Click **Create repository**.
4. On **Code**, check the branch name. These instructions use `main`. If the account uses another default branch, substitute that branch below.
5. Select **Add file → Upload files**. Drag the two folders and the two individual files together onto the page. Use a desktop browser that supports folder uploads. Wait for all the files to load. The list should include `public/index.html`, `public/plumbing/index.html` and `vercel.json`.
6. Enter the commit message `Import Reliable website for Vercel`. For this first upload, choose the default branch if direct commits are allowed. Click **Commit changes**. If GitHub requires a new branch, instead choose **Propose changes**, create a pull request and merge it into the default branch.
7. Return to **Code**. The repository root should contain the four items from step 1 and GitHub’s README. Check that the **public** folder contains the home page and the **assets** folder. A private repository does not prevent visitors from seeing published HTML, JavaScript, images or contact information.

### 3. Prepare Vercel

Use a commercial plan such as [Pro](https://vercel.com/docs/plans/pro-plan) for this company's site. Check your team, billing and spend alerts. Vercel's [terms](https://vercel.com/legal/terms) limit the Hobby plan to personal or non-commercial use.

If the first deployment must remain private, set the team's default deployment protection for new projects to **Vercel Authentication** with **All Deployments** before importing. Record the previous default, since it affects other new projects created on the team. Restore that default after this project's own protection has been verified. If you cannot change the team default, only click Deploy when you are prepared for the generated production address to be publicly reachable.

1. Visit [New Project](https://vercel.com/new). Select the correct Vercel team and GitHub owner.
2. Under **Import Git Repository**, find `reliable-plumbing-electric` and select **Import**. If missing, use **Adjust GitHub App Permissions** or **Configure GitHub App**. In GitHub allow the Vercel app access to this specific repository, save, then refresh the list. An organisation owner may have to approve this.
3. Set the project name, for example `reliable-plumbing-electric`. If it is taken, append `-edgware`. This name only affects the Vercel project and its generated URL.
4. Use the settings below. Select **Deploy**.

| Setting | Value |
| --- | --- |
| Framework preset | Other |
| Root directory | Repository root, shown as `./` |
| Build command | Enable override and leave the box empty |
| Output directory | `public` as configured in vercel.json |
| Install command | Leave at default. No dependencies are required. |
| Environment variables | None |
| Production branch | The GitHub default branch, usually `main` |

Do not select the public folder as the **root**. Vercel needs the configuration file one level above it. Do not type the words "empty" or "none" into the command fields. There is no npm build, API, server, database or GitHub Pages step.

5. On the deployment page wait for **Ready**. Click **Visit** and record the production URL displayed by Vercel. If a build fails, open the deployment logs and check the first error. Confirm that Vercel deployed the same branch and commit you see on GitHub.
6. Verify **Project → Settings → Deployment Protection**. While testing privately, signed-in members should see the site and an unsigned visitor should be challenged. At public launch, switch the project to **Standard Protection** to keep previews restricted and open the production domains. Check in a private browser window. A preview or deployment-specific link may still ask for a login. Use the assigned production domain for customer tests.

### 4. Acceptance tests before touching DNS

Run these tests on a phone and a desktop. Confirm the business has approved the customer-facing content before making it public.

| Check | Expected result |
| --- | --- |
| Visit `/`, `/plumbing/`, `/electrical/`, `/drainage/`, `/bathrooms/` and `/building/` and refresh each page | Each keeps its own page with images and menus. |
| Search for “rewiring” | Takes you to the full and partial rewiring section. |
| Pick Bathrooms on the homepage and request a quote | The service is preselected. Use a fictitious job and test name. |
| Review, edit and copy the draft | Your answers are retained and the message reflects edits. |
| Open the email and SMS links | Check the destination and body. Use a controlled test agreed with the business to confirm receipt before advertising. Never test emergency numbers by calling them. |
| Test `HA8 6LE`, `SW1A 1AA` and an invalid entry | First shows the home area, second prompts a call, third prompts correction. This is a format and district check only. |
| Visit `/electric/`, `/bathroom/` and `/our-team/` | Redirect to `/electrical/`, `/bathrooms/` and `/about/`. |
| Visit `/terms-conditions/`, `/privacy-policy/` and `/cookie-policy/` | Redirect to the appropriate terms or privacy page. |
| Visit a made-up URL such as `/missing-page-test/` | A 404 page appears with working links back into the site. |
| Review `/privacy/`, `/terms/`, `/support/` and `/accessibility/` | Check names, policies and contact routes. |
| Use a keyboard and the mobile menu | Tab reaches the links. Escape closes the menu. Text fits without horizontal scrolling. |

### 5. Confirm business details

- Approve the destination number **07866 311329** and **moqim-qayumi@hotmail.com**. The form creates a draft. Only the customer pressing Send in their app sends it. No record is created on Vercel. If direct submission is needed, add a server-side endpoint with validation, abuse protection, delivery monitoring and an email provider. Keep provider credentials server-side. Review the privacy notice again for any new processing.
- Check that the trading entity is [Reliable Plumbing & Electric Ltd, 16419256](https://find-and-update.company-information.service.gov.uk/company/16419256). Confirm the address, VAT status, permitted work, service area, stated combined experience, insurance, call-out fees and cancellation practices. Check any registration before advertising regulated work.
- Check the privacy notice against the real handling of enquiries, data retention and providers. Confirm that customer terms and any pre-contract paperwork match the way work is agreed. Seek a UK legal review if unsure. This package does not certify legal compliance.
- The imagery is illustrative. Replace the generated portrait and van with approved images of the actual team and vehicle when available. Update the wording about illustrations in the terms and the relevant image descriptions at the same time.
- Back up the old site's files, database, gallery, enquiries and DNS records. Check the old sitemap, important search landing pages and external links for URLs missing from the six redirects. There is no automatic migration of old articles, galleries, accounts or stored form entries.

### 6. Point the existing domain at Vercel

These examples assume you control **reliablepe.co.uk** and want to preserve the existing address without www.

1. Make sure the old host will stay online through the transition. Identify the company managing the domain's active DNS records. It can differ from the domain registrar. Save the previous records and TTL values. Check that your mail service does not depend on the old website IP or a bundled hosting contract.
2. In Vercel, open **Project → Settings → Domains → Add Existing**. Add `reliablepe.co.uk` to Production. Add `www.reliablepe.co.uk` too. Choose a permanent redirect from www to the bare domain. Remove any opposite redirect before enabling it.
3. At the active DNS provider, keep the existing nameservers. For the bare domain, use the A record shown by Vercel, usually host `@` or a blank host. For www use a CNAME with host `www` and the exact target Vercel shows. Do not include https or a path. If prompted for a TXT verification record, copy both the host and value precisely. Check whether your provider appends the domain automatically.
4. Replace only conflicting website records on those names. Watch for a stale AAAA record that can send IPv6 users to the old server. Do not erase unrelated records, MX records for inbound mail, SPF, DKIM, DMARC, verification records or mail subdomains. If MX points at the bare domain, check with the email provider before changing its A record.
5. Wait until Vercel confirms the DNS configuration for both names and issues the HTTPS certificate. Check `https://reliablepe.co.uk/` and `https://www.reliablepe.co.uk/plumbing/` in an incognito window and on mobile data. The second address should land on the matching page without www. Verify the business can still receive and send email.
6. Keep the old hosting available until the change has settled and all tests pass. If the old hosting includes email, confirm continuity before cancelling it. If the initial migration fails, restore the old web DNS records from your backup. DNS caches can delay the switch back.
7. After launch, review the business listing, search indexing, high-value legacy URLs and any 404s. Submit a sitemap in Google Search Console once your final host and page list are confirmed.

### 7. Update or restore the site

Use a separate GitHub branch for changes. Test the Vercel preview linked to the pull request. Merge into the production branch to publish. For an issue after a later release, open the Vercel project overview, choose **Instant Rollback** on the Production Deployment tile and select the last working production deployment. Correct or revert the bad commit in GitHub too. Vercel disables automatic production domain assignment after a rollback. Test the fixed commit on a preview and follow Vercel’s **Undo a rollback** steps when ready to restore automatic assignment.

For edits across all pages, work in a copy of the repository. The optional generator uses Python 3.10 or newer and the standard library. Edit `source/build.py` for shared layouts, contact information and policy text, `source/content.py` for service descriptions, and `source/icons.py` for icons. Search the whole project for the old phone, email or area when changing them. Edit interaction code in `public/app.js` and styling in `public/style.css`. Keep the fonts and licence under `public/assets/`.

From the repository root on Windows, regenerate HTML and search data after source edits and check the output with these commands if Python is installed.

```powershell
py -3 -B source/build.py
py -3 -B source/check.py
```

Commit the regenerated public files and changed source together. Vercel serves the committed output directly. Editing just the Python files will leave the published site unchanged. A later rebuild will overwrite manual edits to generated HTML, the logo SVG and search data.

### Troubleshooting

| Symptom | First thing to check |
| --- | --- |
| Vercel cannot see the repository | GitHub App repository permissions and selected team |
| Home page returns 404 | `public/index.html` must exist at this exact path in the deployed GitHub commit |
| Unstyled page or missing images | Check `/style.css` and `/assets/reliable.webp`. Confirm the published directory is `public` and filenames match case. |
| Vercel tries to run npm or Python | Choose Other, clear any Build Command and verify the configuration file is at the root |
| Domain works for you but asks customers to sign in | Check project protection and whether you shared a preview link |
| Some visitors see the old site | Check authoritative DNS, old AAAA records and cache expiry |
| Quote never arrives | Check the customer actually sent the draft. Test the mailbox and its spam folder. There is no server-side submission log. |

### Official references

- [GitHub repository creation](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository) and [uploading folders](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)
- [Vercel GitHub integration](https://vercel.com/docs/git/vercel-for-github), [static builds](https://vercel.com/docs/builds/configure-a-build), [configuration](https://vercel.com/docs/project-configuration/vercel-json) and [access controls](https://vercel.com/docs/deployment-protection)
- [Vercel domain setup](https://vercel.com/docs/domains/working-with-domains/add-a-domain), [verification and HTTPS](https://vercel.com/docs/domains/set-up-custom-domain) and [rollback](https://vercel.com/docs/instant-rollback)
- [UK company disclosures](https://www.gov.uk/running-a-limited-company/signs-stationery-and-promotional-material) and [ICO privacy information](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-be-informed/)
