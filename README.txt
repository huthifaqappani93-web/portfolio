HUTHIFA QABBANI - PORTFOLIO WEBSITE   (English guide - the Arabic guide is README-AR.txt)
=====================================================================================

1) PUBLISH ON GITHUB PAGES (free) - ONE TIME
   a. Create a GitHub account, then  New repository  (Public). Default branch must be "main".
   b. Extract this ZIP and upload ALL of its contents to the repository (Add file > Upload files).
      IMPORTANT: the hidden folder ".github" must be uploaded too.
        - Windows: it is visible, just select everything.
        - Mac: press Cmd+Shift+. in Finder to show hidden folders, then select everything.
      After uploading, check that this file exists in the repository:  .github/workflows/deploy.yml
      If it is missing: Add file > Create new file, type the name  .github/workflows/deploy.yml
      and paste the content of  deploy-workflow.txt  (included in this ZIP), then Commit.
   c. Repository  Settings > Pages > "Build and deployment" > Source = GitHub Actions.
   d. Open the  Actions  tab and wait for a green check (1-2 minutes). If the first run is red because
      Pages was not enabled yet, open Actions > "Build and deploy portfolio" > Run workflow.
   e. Your site address is shown in Settings > Pages.

2) ADD A NEW PROJECT  (no code editing)
   a. On your computer make a folder named after the project, e.g.   luxury-perfume-box
      and put its images inside, numbered in the order you want:  01.jpg  02.jpg  03.jpg ...
      (any number of images: 1 or 20+).
   b. On GitHub open the folder of its category inside  projects/ :
          branding   graphic-design   packaging   social-media   web-app   video
      then  Add file > Upload files, drag the project folder in, and press Commit.
   c. Wait 1-2 minutes (Actions tab). The project appears on the site under its category, and under ALL.

   Optional inside the project folder:
      cover.jpg   the card image on the grid (if missing, the first image is used).
      info.txt    line 1 = the title shown on the site, the following lines = description.
   If there is no info.txt, the title is made from the folder name (luxury-perfume-box > "Luxury Perfume Box").

3) DELETE A PROJECT
   On GitHub open its folder, use the "..." menu > Delete directory, then Commit. It disappears from the site.

4) ORDER OF PROJECTS
   Sorted by folder name. Put numbers in front (01-, 02-, 03- ...) to control the order.

5) RULES THAT AVOID PROBLEMS
   - Folder and file names: English letters, numbers and "-" only, no spaces if possible.
   - Keep the same letters (upper/lower case) - GitHub is case-sensitive.
   - Images: JPG / PNG / WEBP, width 1600-2000px, ideally under 500KB each.
   - Do not rename the 6 category folders. Put each project inside the right one.
   - A project folder with no images is ignored.
   - The demo project  projects/branding/01-sample-project  is only an example: delete it.
   - If something does not appear: check the Actions tab (a red X means an error), check the category folder,
     then refresh the page with Ctrl+Shift+R.

6) CV
   The file is  cv/Huthifa-Qabbani-CV.pdf  and visitors download it as "Huthifa Qabbani CV.pdf".
   To update it, upload a new PDF with the SAME name into the cv folder (it replaces the old one).

7) FACEBOOK / INSTAGRAM LINKS
   Open index.html on GitHub (pencil icon), search for  aria-label="Facebook"  and  aria-label="Instagram",
   replace href="#" with your profile links, then Commit.

8) LATER: YOUR OWN SERVER
   Upload everything except the  .github  and  tools  folders. If the server has PHP, the site reads the
   project folders by itself (api/projects.php) - same workflow: add or delete project folders.
   Test: open yourdomain/api/projects.php, you should see a text list (JSON).
   Without PHP, run  python3 tools/build-projects.py  on your computer after changing projects.

FILES
   index.html  css/  js/  assets/ (logo, images, icons, fonts)  cv/  projects/  api/projects.php
   projects-data.json / projects-data.js (generated list)  tools/build-projects.py  .github/workflows/deploy.yml
Google Fonts (Space Grotesk, Plus Jakarta Sans, Caveat) load from the internet.
