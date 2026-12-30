# Profile location sync

The profile owner's public GitHub **Location** is the source of truth. The
workflow copies that text into the profile README, beside the school and degree.

## Use

Edit the Location field on your GitHub profile and save it. The
[Sync profile location workflow](https://github.com/LuisQin01/LuisQin01/actions/workflows/sync-profile-location.yml)
checks every five minutes. GitHub may delay scheduled jobs, so this interval is
not a guarantee of an update within five minutes. Refresh your profile after
the workflow finishes.

To request an update sooner, open the workflow link, select **Run workflow**,
and run it on the default branch. This still depends on runner availability.

No device location service, running computer, personal access token, or custom
repository secret is required. The workflow uses its built-in GitHub token
with repository contents write permission. It never changes the profile's
Location field.

## Behavior

- A changed location creates a README commit; an unchanged location creates none.
- Clearing Location removes both the pin and its leading separator from README.
- Unicode and punctuation are preserved; HTML-sensitive characters are escaped.
- An API failure leaves the previous text in place and fails the workflow.
- Concurrent README edits are preserved by reading the current file and using
  its SHA. A confirmed conflict is retried once with a fresh read.
- Only the region between `<!-- PROFILE_LOCATION:START -->` and
  `<!-- PROFILE_LOCATION:END -->` is managed. Keep exactly one marker pair
  when editing the README.

GitHub can disable schedules in public repositories after 60 days without
repository activity. If sync stops after a long inactive period, open Actions
and re-enable this workflow.

## Maintenance

Run `python3 -m unittest discover -s tests -p 'test_sync_profile_location.py'`
to check the update behavior. A read-only live comparison is available with
`python3 scripts/sync_profile_location.py --dry-run`.

References:
- [GitHub scheduled workflow behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
- [Using the built-in GitHub token](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token)
