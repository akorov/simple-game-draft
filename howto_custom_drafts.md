# How to make custom drafts

To create a draft, the following steps are required:
1. Make a directory under `DraftConfigs`. This should probably be named after your game. That's what the script will show as soon as you run it.
2. Create and fill out `DraftConfigs/<directory-from-step-1>/draftees.json`. This file contains a list of all things you plan on drafting, whether it's units, weapons, magic, factions, even freeform rules.
3. Create and fill out `DraftConfigs/<directory-from-step-1>/pools.json`. This file arranges draftees into pools, such as "All weapons", "Only Swords", "All Characters", "Characters that are not OP", "Potions" and such.
4. Create and fill out `DraftConfigs/<directory-from-step-1>/drafts.json`. This file arranges pools into a draft, telling the script that you'd like to draw 10 not OP characters, 3 Swords for each character and also only 1 Potion.

To create these files, use plain text or code editor, not rich text processors. This means things like Notepad/VSCode/Notepad++ and not like Google Docs/MS Word/LibreOffice Writer.

Assuming you didn't make mistakes, the script will be able to list your newly added game and be able to run drafts on it. Now, onto the details for each file.

## draftees.json
All actual entities that you want to draft are defined in this file. This is where characters, weapons, magic items, specific rules and restrictions can go.

This file has the simplest structure of the three. Start with a single top-level key `draftees` and an array:
```json
{
	"draftees": [

    ]
}
```
In the array, put objects containing `id`, `name` and `comment` fields.
```json
{
	"draftees": [
        {"id": 1,  "name": "Imca",       "comment": "Story Chapter 1"},
        {"id": 2,  "name": "Gloria",     "comment": "Story Chapter 3"}
    ]
}
```
- `id` doesn't have to be contigious, but it has to be unique for each entry within this file.
- `name` is what the item represents. This can be some game entity, but really anything you want, such as "Rule: only drive backwards!!!".
- `comment` will also be printed into the resulting draft. This can be a helpful reminder such as where to get this character or item, or a "haha good luck working with this" if you'd like.

For a longer example, here are some characters, jobs and vehicles from `Valkyria Chronicles 3`:
```json
{
	"draftees": [
		{"id": 1,  "name": "Imca",       "comment": "Story Chapter 1"},
		{"id": 2,  "name": "Gloria",     "comment": "Story Chapter 3"},
		{"id": 3,  "name": "Kurt",       "comment": "Story Chapter 1"},
		{"id": 4,  "name": "Alfons",     "comment": "Story Chapter 3"},
		{"id": 5,  "name": "Valerie",    "comment": "Story Chapter 3"},
		{"id": 6,  "name": "Riela",      "comment": "Story Chapter 1"},
		{"id": 7,  "name": "Amy",        "comment": "Story Chapter 2"},
		{"id": 8,  "name": "Ada",        "comment": "Fragment (NG) Distorted Pair (Cedric)"},
		{"id": 9,  "name": "Ilmari",     "comment": "Game Clear First load clear save"},

        {"id": 54, "name": "Scout",      "comment": ""},
		{"id": 55, "name": "Trooper",    "comment": ""},
		{"id": 56, "name": "Lancer",     "comment": ""},
		{"id": 57, "name": "Engineer",   "comment": ""},
		{"id": 58, "name": "Armor-Tech", "comment": ""},
		{"id": 59, "name": "Sniper",     "comment": "R&D Ch.3"},
		{"id": 60, "name": "Gunner",     "comment": "R&D Ch.7"},
		{"id": 61, "name": "Fencer",     "comment": "R&D Ch.9"},

		{"id": 73, "name": "Heavy APC",     "comment": ""},
		{"id": 74, "name": "Utility APC",   "comment": ""},
		{"id": 75, "name": "Worker APC",    "comment": "Light APC-3"}
    ]
}
```

**Note**: Powershell's json parser does not like when the last array element has a comma after it. Other parsers may not care or silently ignore it, powershell will spit out an error.


## pools.json
Now that we have *what* we want to randomize, time to arrange it into *pools*. Or, simply put, groups that the script randomly draws from. If you want a "Swords only" draft run, you don't need to worry about pesky "Guns" getting in the way - just make a pool with nothing but swords in it.

The structure is slightly more complicated, but not by much. Still a single top-level key `pools` and an array of objects, now containing `id`, `name` and `comment`, `subpool_prefix` and `draftee_ids` fields.
```json
{
	"pools": [
        {
			"id": 2,
			"name": "Units: NG infantry",
			"comment": "Units obtainable in NG (with DLC/extras)",
			"subpool_prefix": "Units",
			"draftee_ids": [ 
				1,2,3,4,5,6,7,8,10,
				11,12,13,14,15,16,17,18,19,20,
				21,22,23,25,26,27,
				33,34,36,37,38,
				41,43,44,45,46,47,48,49,50,
				52
			]
		},
        {
			"id": 3,
			"name": "Units: NG Nameless",
			"comment": "Only NG Numbered Nameless (no Ilmari/DLC/Extras)",
			"subpool_prefix": "Units",
			"draftee_ids": [ 
				1,2,3,4,5,6,7,8,10,
				11,12,13,14,15,16,17,18,19,20,
				21,22,23
			]
		},
        {
			"id": 1004,
			"name": "Classes: All",
			"comment": "",
			"subpool_prefix": "Classes",
			"draftee_ids": [ 54,55,56,57,58,59,60,61 ]
		},
        {
			"id": 1101,
			"name": "Frames: All",
			"comment": "Includes PG Edelweiss/Narcissius",
			"subpool_prefix": "TankFrame",
			"draftee_ids": [ 
				62,63,64,65,66,67,68,
				69,70,
				71,72,73,74,75
			]
		}
    ]
}
```

- `id` works exactly like id from `draftees.json`. Doesn't have to be contigious, but it has to be unique for each entry within this file.
- `name` will be used when writing out CSVs. The script strips common illegal characters like `: * / \ ? `
- `comment` is there to explain the pool contents in more detail. It will be displayed during draft process.
- `subpool_prefix` is optional and only used for dependent rolls (explained later). If you want to roll, say, a Class for each Character, that's what subpools are for. Keep this short and broad, like a category: `Units`, `Weapons`, `Classes` are good examples.
- `draftee_ids` is the meat of the pool - an array of `id` values from `draftees.json`. Drafting script *does not validate* that you've put in legal ids that actually exist in `draftees.json`. A draftee can be on any amount of pools. It's on you to make drafts in a way that this doesn't cause issues.

## drafts.json
Finally, it's time to build an actual draft. Once again, start with a single top-level key `drafts` and an array of objects.
```json
{
	"drafts": [
        {
			"id": 102,
			"name": "NG Nameless Unrestricted",
			"comment": "NG units without Extra/DLC, no restrictions",
			"pools": [
				{
					"pool_id": 3,
					"default_count": 10
				}
			]
		},
        {
			"id": 2,
			"name": "NG Infantry Free Kurt/Imca/Riela",
			"comment": "NG units with Extras, Kurt/Imca/Riela added",
			"pools": [
				{
					"pool_id": 7,
					"default_count": 15,
					"free_draftees": [ 3,1,6 ]
				}
			]
		},
        {
			"id": 3,
			"name": "NG Infantry Free Kurt 2 Classes",
			"comment": "NG units with Extras, Kurt added, 2 Classes",
			"pools": [
				{
					"pool_id": 6,
					"default_count": 15,
					"free_draftees": [ 3 ],
					"subpools": [
						{ "pool_id": 1004, "count": 2 }
					]
				}
			]
		},
    ]
}
```
- `id` works exactly like id from `draftees.json`. Doesn't have to be contigious, but it has to be unique for each entry within this file.
- `name` will be used to create directory under `Drafts/` when writing out CSVs. The script strips common illegal characters like `: * / \ ? `
- `comment` is to help select desired draft. Consider putting a brief useful explanation in there.
- `pools` is the meat of the draft. More below.

### Simple draft
A draft consists of at least one, but potentially more `pools`. As mentioned before, a draftee can be on *any amount* of pools. Logically, different pools assigned to a draft should probably not contain the same thing, but I'm leaving the possibility open. You never know what does and doesn't make sense in a particular game or ruleset. Maybe someone really wants to roll separately for allowing a character in first and second half of the game.

In its simplest form, a draft contains one pool with `pool_id` and `default_count`:
```json
{
	"drafts": [
        {
			"id": 102,
			"name": "NG Nameless Unrestricted",
			"comment": "NG units without Extra/DLC, no restrictions",
			"pools": [
				{
					"pool_id": 3,
					"default_count": 10
				}
			]
		},
    ]
}
```
- `pool_id` must correspond to desired pool's `id` in `pools.json`
- `default_count` defines the number that will be used if the user doesn't want to type in anything. Put something your game's community agrees on, or whatever you want to use the most.

The draft above will produce something like this when used with the script:
```
...
------------------------------------------------------Begin drafting------------------------------------------------------
Draft contains 1 pool(s)
Press any key to begin or CTRL+C to abort: 

------------------------------------------------------Processing pool------------------------------------------------------

id name               comment                                         
-- ----               -------                                         
 3 Units: NG Nameless Only NG Numbered Nameless (no Ilmari/DLC/Extras)



Enter how many items to draft (default: 10, max: 22): 
Processing random draftees...
Draft result for current pool:

draftee_id draftee_name draftee_comment
---------- ------------ ---------------
         6 Riela        Story Chapter 1
        20 Clarissa     Story Chapter 2
         7 Amy          Story Chapter 2
        12 Felix        Story Chapter 2
         5 Valerie      Story Chapter 3
        14 Annika       Story Chapter 2
         2 Gloria       Story Chapter 3
        18 Margit       Story Chapter 4
        22 Zahar        Story Chapter 6
        13 Leila        Story Chapter 3



Writing CSV: .\Drafts\Valkyria Chronicles 3_NG Nameless Unrestricted_2025-08-06T18-35-42\Units- NG Nameless.csv
...
```
The script creates a directory `Valkyria Chronicles 3_NG Nameless Unrestricted_2025-08-06T18-35-42` which corresponds to `<game name>_<draft name>_<draft time>`, and writes a CSV based on the pool name "Units: NG Nameless".


### Draft with Multiple Pools
`pools` is an array, and each added pool will be processed separately. Each will produce its own CSV. This allows completely independent drafting of, say, `Characters` and `Weapons`.

For example, here pool 1103 is `Tank Frames` and 1104 is `APC frames` - two different types of vehicles in `Valkyria Chronicles 3`.

`pools.json`:
```json
{
    "pools": [
        {
            "id": 1103,
            "name": "Frames: NG Tank",
            "comment": "Tank only, no Edelweiss/Narcissius",
            "subpool_prefix": "TankFrame",
            "draftee_ids": [ 62,63,64,65,66,67,68 ]
        },
        {
            "id": 1104,
            "name": "Frames: APC",
            "comment": "APC only",
            "subpool_prefix": "TankFrame",
            "draftee_ids": [ 71,72,73,74,75	]
        }
    ]
}
```
`drafts.json`:
```json
{
	"drafts": [
        {
            "id": 6,
            "name": "...",
            "comment": "...",
            "pools": [
                {
                    "pool_id": 1103,
                    "default_count": 2
                },
                {
                    "pool_id": 1104,
                    "default_count": 2
                }
            ]
        }
    ]
}
```
Setting it up like this allows to draft a pair of usable Tank Frames and a pair of APC frames, thereby guaranteeing that both vehicle types are in the game in some form.


### Draft with Subpools
Subpools are a feature that allows adding a form of simple dependency to the draft. For example, in `Valkyria Chronicles 3` each character can change class to any of the 8 in the game. A subpool of Classes can "attach" classes to each Character.

First, set up pools in `pools.json`
```json
{
    "pools": [
        {
			"id": 2,
			"name": "Units: NG infantry",
			"comment": "Units obtainable in NG (with DLC/extras)",
			"subpool_prefix": "Units",
			"draftee_ids": [ 
				1,2,3,4,5,6,7,8,10,
				11,12,13,14,15,16,17,18,19,20,
				21,22,23,25,26,27,
				33,34,36,37,38,
				41,43,44,45,46,47,48,49,50,
				52
			]
		},
        {
			"id": 1004,
			"name": "Classes: All",
			"comment": "",
			"subpool_prefix": "Classes",
			"draftee_ids": [ 54,55,56,57,58,59,60,61 ]
		}
    ]
}
```
To create a subpool, add `subpools` key into a pool. Under that key, create an array of objects with `pool_id` and roll `count`.
```json
{
	"drafts": [
        {
			"id": 101,
			"name": "NG Infantry 2 Classes",
			"comment": "NG units (with DLC/extras), 2 classes for each unit",
			"pools": [
				{
					"pool_id": 2,
					"default_count": 15,
					"subpools": [
						{ "pool_id": 1004, "count": 2 }
					]
				}
			]
		}
    ]
}
```
What happens here can be described as such: for each roll on pool_id=2, additionally roll 2 times on pool_id=1004 and associate the results. Subpools do not allow to customize roll count at runtime to reduce inputs required.

Script output will look something like this:
```
------------------------------------------------------Processing pool------------------------------------------------------

id name               comment                                 
-- ----               -------                                 
 2 Units: NG infantry Units obtainable in NG (with DLC/extras)



Enter how many items to draft (default: 15, max: 40): 5
Processing random draftees...
Draft result for current pool:

draftee_id draftee_name draftee_comment                             Classes1_name Classes1_comment Classes2_name Classes2_comm
                                                                                                                 ent          
---------- ------------ ---------------                             ------------- ---------------- ------------- -------------
        17 Giulio       Story Chapter 2                             Scout                          Sniper        R&D Ch.3     
        23 Shin         Story Chapter 4                             Gunner        R&D Ch.7         Lancer                     
        20 Clarissa     Story Chapter 2                             Sniper        R&D Ch.3         Trooper                    
        36 Homer        DLC Edy vs Dahau                            Gunner        R&D Ch.7         Armor-Tech                 
        38 Jaegar       DLC End of a Battle, Beginning of a Journey Scout                          Gunner        R&D Ch.7     



Writing CSV: .\Drafts\Valkyria Chronicles 3_NG Infantry 2 Classes_2025-08-06T19-07-30\Units- NG infantry.csv
```
This is where `"subpool_prefix": "Classes"` of pool 1004 became relevant. `Classes1_name` is built out of subpool_prefix, roll number and name property.

With this, 5 characters with 2 classes each have been drafted. But how about some magic:
```json
{
	"drafts": [
        {
			"id": 105,
			"name": "Reverse Class draft",
			"comment": "For each class, draft 4 characters that are allowed to change into this class",
			"pools": [
				{
					"pool_id": 1004,
					"default_count": 8,
					"subpools": [
						{ "pool_id": 2, "count": 4 }
					]
				}
			]
		}
    ]
}
```
```
------------------------------------------------------------------------------------------------Processing pool------------------------------------------------------------------------------------------------

  id name         comment
  -- ----         -------
1004 Classes: All        



Enter how many items to draft (default: 8, max: 8): 
Processing random draftees...
Draft result for current pool:

draftee_id draftee_name draftee_comment Units1_name Units1_comment                        Units2_name Units2_comment            Units3_name Units3_comment            Units4_name
---------- ------------ --------------- ----------- --------------                        ----------- --------------            ----------- --------------            -----------
        59 Sniper       R&D Ch.3        Gloria      Story Chapter 3                       Annika      Story Chapter 2           Serge       Story Chapter 3           Gisele     
        56 Lancer                       Isara       DLC Welkin vs Dahau                   Felix       Story Chapter 2           Gisele      Story Chapter 9 (Route B) Maximilian 
        58 Armor-Tech                   Ada         Fragment (NG) Distorted Pair (Cedric) Homer       DLC Edy vs Dahau          Nagisa      Passcode HFNQLM6R432RC2HP Margit     
        57 Engineer                     Marina      DLC Edy vs Dahau                      Alicia      DLC Welkin vs Dahau       Cedric      Story Chapter 7           Rosie      
        54 Scout                        Rosie       DLC Welkin vs Dahau                   Alicia      DLC Welkin vs Dahau       Deit        Story Chapter 2           Shin       
        61 Fencer       R&D Ch.9        Susie       DLC Edy vs Dahau                      Gisele      Story Chapter 9 (Route B) Leila       Story Chapter 3           Imca       
        55 Trooper                      Alfons      Story Chapter 3                       Eleanor     Passcode QZXRF9WCY59MX7SF Isara       DLC Welkin vs Dahau       Edy        
        60 Gunner       R&D Ch.7        Amy         Story Chapter 2                       Annika      Story Chapter 2           Elliot      Story Chapter 9 (Route A) Susie      
```
Same pools, but instead of assignining Classes to Units, we can now make a list of Units that are allowed in each class. Granted, there is no exclusion built in, but it makes sense for the game. It might for yours.

**Note**: Many subpools or subpools with many rolls will may look nice on the console output unless you make it REALLY wide. CSV would be your main source in that case.

### Draft with Free Draftees
Sometimes, games have things that simply MUST be given to progress. Sometimes, a community wants a rule to guarantee a certain thing being available. Sometimes, a plan B is in order.

That's what Free Draftees feature is for. Assigning Free Draftees will tackle them onto whatever was randomized.

Free draftees are not cross-checked against random pool. Again, it's up to you to set it up in a way that makes sense for your game.

Example draft that guarantees 3 main characters of `Valkyria Chronicles 3`, Kurt/Riela/Imca:

`pools.json` excludes Kurt (id 3), Riela (id 6) and Imca (id 1):
```json
{
    "pools": [
        {
            "id": 7,
            "name": "Units: NG infantry no Main",
            "comment": "Units obtainable in NG (with DLC/extras, no Kurt/Riela/Imca)",
            "subpool_prefix": "Units",
            "draftee_ids": [ 
                2,4,5,7,8,10,
                11,12,13,14,15,16,17,18,19,20,
                21,22,23,25,26,27,
                33,34,36,37,38,
                41,43,44,45,46,47,48,49,50,
                52
            ]
        }
    ]
}
```
`drafts.json` uses a pool without MCs and adds them separately:
```json
{
	"drafts": [
        {
			"id": 2,
			"name": "NG Infantry Free Kurt/Imca/Riela",
			"comment": "NG units with Extras, Kurt/Imca/Riela added",
			"pools": [
				{
					"pool_id": 7,
					"default_count": 15,
					"free_draftees": [ 3,1,6 ]
				}
			]
		}
    ]
}
```
Drafting script will then mention `Processing free draftees...` and include them at the top of the generated draft.
```

------------------------------------------------------Processing pool------------------------------------------------------

id name                       comment                                                     
-- ----                       -------                                                     
 7 Units: NG infantry no Main Units obtainable in NG (with DLC/extras, no Kurt/Riela/Imca)



Result will include 3 free draftee(s).
Enter how many items to draft (default: 15, max: 37): 
Processing free draftees...
Processing random draftees...
Draft result for current pool:

draftee_id draftee_name draftee_comment                            
---------- ------------ ---------------                            
         3 Kurt         Story Chapter 1                            
         1 Imca         Story Chapter 1                            
         6 Riela        Story Chapter 1                            
        25 Aliasse      Passcode 2QHKAEF28MHMXCN7                  
        41 Largo        DLC Welkin vs Dahau                        
        27 Anisette     Passcode JTWFXB8Y74A5FJWP                  
        11 Frederica    Obtain 10 Medals                           
        18 Margit       Story Chapter 4                            
        19 Serge        Story Chapter 3                            
        17 Giulio       Story Chapter 2                            
        23 Shin         Story Chapter 4                            
        46 Nagisa       Passcode HFNQLM6R432RC2HP                  
        43 Lynn         DLC Edy vs Dahau                           
        15 Cedric       Story Chapter 7                            
        38 Jaegar       DLC End of a Battle, Beginning of a Journey
        12 Felix        Story Chapter 2                            
        21 Deit         Story Chapter 2                            
        37 Isara        DLC Welkin vs Dahau                
```

If a draft has subpools, they will be applied to free draftees.

The below example will produce Kurt and some random units (default 15), all of which have 2 classes randomly selected for them.
```json
{
	"drafts": [
        {
            "id": 3,
            "name": "NG Infantry Free Kurt 2 Classes",
            "comment": "NG units with Extras, Kurt added, 2 Classes",
            "pools": [
                {
                    "pool_id": 6,
                    "default_count": 15,
                    "free_draftees": [ 3 ],
                    "subpools": [
                        { "pool_id": 1004, "count": 2 }
                    ]
                }
            ]
        }
    ]
}
```