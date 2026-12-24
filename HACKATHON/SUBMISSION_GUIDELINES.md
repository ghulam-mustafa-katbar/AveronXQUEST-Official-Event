# GitHub Submission Guidelines

This is a proposed workflow; organizers must confirm the registration system, repository settings, and deadline before the event.

## Two repositories, two purposes

1. **Team project repository:** an independent repository owned by the team or a member. Put source code, tests, setup instructions, assets, and the full project README here.
2. **Official event repository:** a short permanent submission record under `submissions/<registered-team-name>/README.md`. Do not copy the full project source into this repository.

## Participant steps

1. Register through the official registration system once its link is published. A GitHub PR is not event registration.
2. Form/join a confirmed team and select one organizer-approved problem.
3. Create an independent project repository. Document how to run the demo and keep credentials out of Git.
4. Fork the official AveronXQUEST repository and clone your fork.
5. Copy `templates/TEAM_SUBMISSION_TEMPLATE.md` to `submissions/<registered-team-name>/README.md`; replace every placeholder and use the registered team name.
6. Link the project repository and, where applicable, a working demo and demo video. Make the links accessible to reviewers; do not include private access tokens.
7. Commit the submission record to your fork and open a PR against the official repository's default branch.
8. Use a title such as `[SUBMISSION] Team Name - Project Title`; complete the PR template and answer organizer feedback on the same PR.
9. Wait for an organizer decision. Automated checks only verify format and do not verify registration, originality, safety, or eligibility. Never merge your own submission.

## Required information

Team name; project title; problem ID and title; approved track; team leader and members with GitHub usernames; project summary and problem addressed; solution overview; technologies; AI tools/models; open-source dependencies and licenses; key features; project repository URL; demo URL (or explain why unavailable); demo video where applicable; and known limitations.

The template intentionally does not request phone numbers, email addresses, student IDs, or other personal data.

## Review and duplicate submissions

- One team folder represents one team's official entry. If the same team needs to correct a PR, update that PR rather than making a duplicate.
- If a second PR is opened accidentally, explain the relationship and ask organizers which one to retain.
- Teams must not edit another team's folder.
- Reviewers check template completeness, team identity through organizer processes, problem/track validity, accessible links, basic safety, and conflicts/duplicates. Request changes with a clear explanation.
- Only authorized organizers decide acceptance and merge. Do not merge automatically or treat checks as approval.

## Organizer review checklist

- [ ] The PR adds or updates exactly the intended team's submission record.
- [ ] Required fields are present and placeholders removed.
- [ ] Problem and track match the published approved list.
- [ ] Team and registration details are checked through the approved private process.
- [ ] Project/demo links are relevant and accessible without requesting secrets.
- [ ] AI, third-party, and dataset use is disclosed.
- [ ] No obvious credentials or personal data are exposed.
- [ ] Reviewer concerns and decision are recorded; an organizer performs any merge.
