# JMC BPO Services
A four-page responsive site for JMC BPO Services. Light and dark modes follow the device setting.

## Preview and edit
From the repository root, run `python3 -m http.server 8000` and open http://localhost:8000. Modify the HTML template in `build.py`, then run `python3 build.py` to regenerate the HTML. Styles, browser JavaScript and images are at the repository root. Run `python3 check.py` to check the internal links and assets. No package manager or server runtime is required on the web host.

## Launch on GoDaddy
1. In GoDaddy Web Hosting (cPanel), identify the document root for the intended domain. The primary domain typically uses `public_html`; use the folder shown in cPanel Domains for any other domain. Back up the current site and deploy to a staging subdomain before replacing it.
2. Upload the GoDaddy ZIP to that document root. It contains the HTML, CSS, JavaScript and assets at its top level; the Python scripts and GitHub Pages settings are not needed on GoDaddy. Extract it and remove the ZIP from the web root.
3. Open the HTTPS domain. Check navigation, images and Contact Us. Submit a synthetic enquiry and check management@jmcbpo.com for either the FormSubmit activation email or the test notification. Activate if needed, then submit a second test to confirm inbox delivery. FormSubmit processes submissions; Telegram is not in this release.
4. Preserve MX and other mail records if website DNS must change. Use the hosting dashboard's exact web records, and only change them after staging checks. If you only have a GoDaddy domain or a Website Builder plan, you still need hosting that accepts static files.

[GoDaddy cPanel upload instructions](https://www.godaddy.com/help/upload-files-using-my-web-hosting-cpanel-file-manager-3239)

This repository retains its existing GitHub Pages custom-domain configuration. If moving hosting to GoDaddy, verify DNS routing and keep email records unchanged.
