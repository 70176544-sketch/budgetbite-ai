# START HERE - BudgetBite AI (easy steps)

## In VS Code
1. Unzip this folder.
2. Open VS Code -> File -> Open Folder -> select `budgetbite-ai`.
3. Open Terminal in VS Code (Terminal -> New Terminal).
4. Run one by one:
   ```
   pip install -r requirements.txt
   python train_model.py
   streamlit run app.py
   ```
5. Website opens in browser. Test: Budget Rs. 1200, Persons 4.
   It should show Rs. 300 per person.

## Location - how it works
- Choose "Use my current location": your browser/phone asks permission,
  then gives latitude + longitude. This works on localhost or HTTPS.
- If you click Block, choose "Select area manually" instead.
- Restaurant locations and prices are from `data/menu.csv`
  (sample data, not live prices).

## Upload to GitHub (public)
1. In VS Code/Antigravity click Source Control (left side).
2. Initialize Repository -> write message `BudgetBite AI` -> Commit.
3. Publish to GitHub -> sign in -> choose **Public** -> name `budgetbite-ai`.
4. Open the repo link in incognito window to check it is public.
5. Send that link + your video link to sir.

## Video (3-4 minutes)
1. Problem: students have limited budget, group of friends.
2. Show website: Rs. 1200, 4 persons, location, best meal, map.
3. Show train_model.py and results/metrics.json.
4. Show GitHub repo. Say clearly: sample prices, not live.
