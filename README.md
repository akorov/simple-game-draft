# What is Simple Game Draft?
This is a script to create and run custom random game drafts. Game drafts are a pastime where certain game elements are randomized to create challenge, replay value and such. Fire Emblem games are an example of a popular draft target.

Powershell and Python versions are available. The latter is mostly meant for linux/mac OS folks. Powershell is the reference version.

# Features

- No installation: powershell script should work out of the box on Windows 10+, any modern linux has python3 (no extraneous modules needed).
- Customizable drafts: write your own draft with multiple pools, guaranteed items and per-item dependent rolls.
- CSV export once the draft is complete.

# How to use

1. Download zip or clone the repo somewhere you have write access to.
2. Create custom draft configs for your game under `DraftConfigs` directory.
3. Run the script (e.g. `right click->Run with Powershell` or other method).
4. Follow the prompts to select your game and complete a draft.
5. Check `Drafts/<your-game-name>_<draft-timestamp>/` directory for CSVs containing the output.

Custom draft config creation is explained in `howto_custom_drafts.md`.

A typical script flow will look something like this:

Pick a game:
```
---------------------------------------------------Available Games---------------------------------------------------

id name
-- ----
 1 Valkyria Chronicles 3



Enter game id: 1
```
Pick a draft:
```
---------------------------------------------------Available drafts---------------------------------------------------

 id name                                          comment
 -- ----                                          -------
  1 NG Infantry Free Kurt                         NG units with Extras, Kurt added
  2 NG Infantry Free Kurt/Imca/Riela              NG units with Extras, Kurt/Imca/Riela added
  3 NG Infantry Free Kurt 2 Classes               NG units with Extras, Kurt added, 2 Classes
  4 NG Infantry Free Kurt/Imca/Riela 2 Classes    NG units with Extras, Kurt/Imca/Riela added, 2 Classes
  5 NG Infantry Free Kurt Draft Frames            NG units with Extras, Kurt added, Tank/APC frames pooled
  6 NG Infantry Free Kurt 2 Classes Double Frames NG units with Extras, Kurt added, 2 classes, Tank/APC separate
100 NG Infantry Unrestricted                      NG units (with DLC/extras), no restrictions
101 NG Infantry 2 Classes                         NG units (with DLC/extras), 2 classes for each unit
102 NG Nameless Unrestricted                      NG units without Extra/DLC, no restrictions
105 Reverse Class draft                           For each class, draft 4 characters that are allowed to change into...
999 Unrestricted 1 Class Draft Frames             Playability not guaranteed



Enter a draft id: 1
```

Draft every separate pool in the draft one by one:
```
---------------------------------------------------Selected draft---------------------------------------------------

id name                  comment
-- ----                  -------
 1 NG Infantry Free Kurt NG units with Extras, Kurt added



---------------------------------------------------Begin drafting---------------------------------------------------
Draft contains 1 pool(s)
Press any key to begin or CTRL+C to abort:

---------------------------------------------------Processing pool---------------------------------------------------

id name                       comment
-- ----                       -------
 6 Units: NG infantry no Kurt Units obtainable in NG (with DLC/extras, no Kurt)



Result will include 1 free draftee(s).
Enter how many items to draft (default: 15, max: 39): 5
Processing free draftees...
Processing random draftees...
Draft result for current pool:

draftee_id draftee_name draftee_comment
---------- ------------ ---------------
         3 Kurt         Story Chapter 1
        41 Largo        DLC Welkin vs Dahau
        33 Edy          DLC Edy vs Dahau
        17 Giulio       Story Chapter 2
        11 Frederica    Obtain 10 Medals
         5 Valerie      Story Chapter 3



Writing CSV: .\Drafts\Valkyria Chronicles 3_NG Infantry Free Kurt_2025-08-13T09-19-56\Units- NG infantry no Kurt.csv
---------------------------------------------------Draft Complete---------------------------------------------------
Press any key to exit:

```