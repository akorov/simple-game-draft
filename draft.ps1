# Cosmetic settings
$charwidth = $(Get-Host).UI.RawUI.BufferSize.ToString().Split(",")| Select-Object -First 1
$equalsize = ([int]$charwidth - 16)/2-1


# Get a list of games that (maybe) have draft configs
$games = @()
$k = 1
Get-ChildItem -Path ".\DraftConfigs\" -Directory | ForEach-Object {
    If(
    (Test-Path ".\DraftConfigs\$($_)\draftees.json" -PathType Leaf) -and 
    (Test-Path ".\DraftConfigs\$($_)\pools.json" -PathType Leaf) -and 
    (Test-Path ".\DraftConfigs\$($_)\drafts.json" -PathType Leaf)
    ){
        $games += [pscustomobject]@{
            id = $k
            name = $_
        }
        $k++
    }
}

# Prompt for game selection
Write-Host -ForegroundColor Green -BackgroundColor Black "$('-'*$equalsize)Available Games$('-'*$equalsize)"
$games | Format-Table -Property id,name | Out-String | Write-Host

$selected_game_id = -1
Do {
    $selected_game_id = Read-Host "Enter game id"
} While ($games.id -notcontains $selected_game_id) 
$game = $games | Where-Object {$_.id -eq $selected_game_id}

# Read configs
$draftees = Get-Content -Raw ".\DraftConfigs\$($game.name)\draftees.json" | ConvertFrom-Json
$pools = Get-Content -Raw ".\DraftConfigs\$($game.name)\pools.json" | ConvertFrom-Json
$drafts = Get-Content -Raw ".\DraftConfigs\$($game.name)\drafts.json" | ConvertFrom-Json

$selected_draft_id = -1
$draft_ids = $drafts.drafts | ForEach-Object {"$($_.id)"}

# List drafts
Write-Host -ForegroundColor Green -BackgroundColor Black "$('-'*$equalsize)Available drafts$('-'*$equalsize)"
$drafts.drafts | Format-Table -Property id,name,comment | Out-String | Write-Host

# Prompt for draft selection
Do {
    $selected_draft_id = Read-Host "Enter a draft id"
} While ($draft_ids -notcontains $selected_draft_id) 
$draft = $drafts.drafts | Where-Object { $_.id -eq $selected_draft_id }

# Print selected draft
Write-Host -ForegroundColor Green -BackgroundColor Black "$('-'*$equalsize)Selected draft$('-'*$equalsize)"
$draft | Format-Table -Property id,name,comment | Out-String | Write-Host

# Start drafting process
Write-Host -ForegroundColor Green -BackgroundColor Black "$('-'*$equalsize)Begin drafting$('-'*$equalsize)"
Write-Host "Draft contains $($draft.pools.Length) pool(s)"
Read-Host "Press any key to begin or CTRL+C to abort"

# settings for CSV dump
$timestamp = Get-Date (Get-Date).ToUniversalTime() -UFormat '+%Y-%m-%dT%H-%M-%S'
$draft_path = ".\Drafts\$($game.name)_$($draft.name -replace "[:\\\/\*\?\<\>\|]", "-")_$($timestamp)"
If( !(Test-Path $draft_path -PathType Container) ){
    New-Item -ItemType Directory -Force -Path $draft_path | Out-Null
}

# Process pools in the draft
$draft.pools | ForEach-Object {
    # Print pool info
    $pool_id = $_.pool_id
    $pool = $pools.pools | Where-Object { $_.id -eq $pool_id }
    Write-Host -ForegroundColor Yellow -BackgroundColor Black "$('-'*$equalsize)Processing pool$('-'*$equalsize)"
    $pool | Format-Table -Property id,name,comment | Out-String | Write-Host

    If (Get-Member -InputObject $_ -Name "free_draftees" -MemberType Properties) {
        Write-Host "Result will include $($_.free_draftees.Count) free draftee(s)."
    }

    # Prompt for roll count
    $roll_count = $_.default_count
    Do { 
        $roll_count = Read-Host "Enter how many items to draft (default: $($_.default_count), max: $($pool.draftee_ids.Count))"
        If($roll_count.Length -lt 1) {$roll_count = $_.default_count}
    } While ([int]$roll_count -le 0 -or [int]$roll_count -gt $pool.draftee_ids.Count)

    # Do rolling
    $ResultingDraft = @()
    # Process free draftees
    If (Get-Member -InputObject $_ -Name "free_draftees" -MemberType Properties) {
        Write-Host "Processing free draftees..."
        $_.free_draftees | ForEach-Object {
            $draftee_id = $_
            $draftee = $draftees.draftees | Where-Object { $_.id -eq $draftee_id }
            $new_draftee = [pscustomobject]@{
                draftee_id = $draftee.id
                draftee_name = $draftee.name
                draftee_comment = $draftee.comment
            }
            # subpools
            If (Get-Member -InputObject $_ -Name "subpools" -MemberType Properties) {
                $_.subpools | ForEach-Object {
                    $subpool_id = $_.pool_id
                    $subpool = $pools.pools | Where-Object { $_.id -eq $subpool_id }
                    $shuffled_subpool = $subpool.draftee_ids | Sort-Object {Get-Random}
                    $j = 0
                    While ($j -lt $_.Count){
                        $subpool_draftee = $draftees.draftees | Where-Object { $_.id -eq $shuffled_subpool[$j] }
                        $new_draftee | Add-Member -MemberType NoteProperty -Name "$($subpool.subpool_prefix)$($j+1)_name" -Value "$($subpool_draftee.name)"
                        $new_draftee | Add-Member -MemberType NoteProperty -Name "$($subpool.subpool_prefix)$($j+1)_comment" -Value "$($subpool_draftee.comment)"
                        $j++
                    }
                }
            }
            $ResultingDraft += $new_draftee
        }
    }
    # Process random pool
    Write-Host "Processing random draftees..."
    $shuffled_list = $pool.draftee_ids | Sort-Object {Get-Random}
    $i = 0
    While ($i -lt $roll_count){
        $draftee = $draftees.draftees | Where-Object { $_.id -eq $shuffled_list[$i] }
        $new_draftee = [pscustomobject]@{
            draftee_id = $draftee.id
            draftee_name = $draftee.name
            draftee_comment = $draftee.comment
        }
        # subpools
        If (Get-Member -InputObject $_ -Name "subpools" -MemberType Properties) {
            $_.subpools | ForEach-Object {
                $subpool_id = $_.pool_id
                $subpool = $pools.pools | Where-Object { $_.id -eq $subpool_id }
                $shuffled_subpool = $subpool.draftee_ids | Sort-Object {Get-Random}
                $j = 0
                While ($j -lt $_.Count){
                    $subpool_draftee = $draftees.draftees | Where-Object { $_.id -eq $shuffled_subpool[$j] }
                    $new_draftee | Add-Member -MemberType NoteProperty -Name "$($subpool.subpool_prefix)$($j+1)_name" -Value "$($subpool_draftee.name)"
                    $new_draftee | Add-Member -MemberType NoteProperty -Name "$($subpool.subpool_prefix)$($j+1)_comment" -Value "$($subpool_draftee.comment)"
                    $j++
                }
            }
        }
        $ResultingDraft += $new_draftee
        $i++
    }
    # Output the pool
    Write-Host -ForegroundColor Yellow -BackgroundColor Black "Draft result for current pool:"
    $ResultingDraft | Format-Table | Out-String | Write-Host
    
    # csv dump
    $csv_path = "$($draft_path)\$($pool.name -replace "[:\\\/\*\?\<\>\|]", "-").csv"
    Write-Host "Writing CSV: $($csv_path)"
    $ResultingDraft | ConvertTo-Csv -NoTypeInformation | Out-File -Encoding utf8 -FilePath $csv_path
}

Write-Host -ForegroundColor Green -BackgroundColor Black "$('-'*$equalsize)Draft Complete$('-'*$equalsize)"
Read-Host "Press any key to exit"