# Project constitution: DevOps Troubleshooting Handbook

Standing rules. Every design, plan and change is checked against this page. Only the owner changes it. Adopted from Spec Kit's "constitution" idea, 14 December 2026.

## The reader

1. **Any operating system.** The owner: "as a devops you might never no which os you will work on or what your client has so make sure everything is well written". A step must say where it works. Claims about a command are proven in the probe or verify VMs, never written from memory.
2. **Readable during an outage.** Reference reading (sidebar, search, links) is never locked, never waits on an animation, and shows the reader what they opened.
3. **Plain English.** Short sentences, no marketing tone, one name per thing.

## The product

4. **One offline file.** `index.html` works from a USB drive with no network: no downloaded fonts, images, scripts or data. Effects that need WebGL are optional extras, never the only way to see something.
5. **Size.** `index.html` stays under 15,950,000 bytes. Each project states its own byte budget and tests it.
6. **Links keep working.** Heading ids, `#mNN` anchors and saved URLs are not broken by a change. Old ids are mapped, not dropped.
7. **Accessibility floor.** Text contrast at least 4.5:1 in both themes; everything works by keyboard with a visible focus ring; all motion is off under `prefers-reduced-motion`; colour never carries meaning alone.
8. **No personal data.** No personal names, home paths, host names, emails or tokens in any committed file. Run `research/prepublish_scan.py` before publishing.

## How work is done

9. **Build and tests in Docker.** `docker build --target handbook-build .` is the gate; `--target export` refreshes `index.html`. Nothing depends on the host beyond Docker, KVM and Python 3.
10. **Never on the host.** Handbook commands and alternatives run only in lab containers or the probe and verify VMs.
11. **Design, then plan, then build.** Anything beyond a small fix gets a design in `docs/superpowers/specs/` that the owner approves, then a plan in `docs/superpowers/plans/`, then the build.
12. **Who does what.** Fable 5.2 plans, designs, drafts content and reviews. Opus 5.5 implements. Each task is built, reviewed by a separate agent, then committed locally.
13. **Decisions go to the owner** as questions, with the recommended option marked. A design writes the owner's decisions as theirs and proposals as proposals.
14. **Work locally; push only when the owner asks** for that push.
15. **Third-party code or content** (a tool, a skill, an icon set, a library) is added only with the owner's OK, and its name, licence text and what was used are recorded in the repo's third-party note.
16. **Checked content is not edited casually.** Code blocks and sample outputs that the verify VM checked change only with a new check.
17. **Converge before done.** Every change ends with a converge check: the result is compared with its design, point by point, and gaps are listed and closed or put to the owner.
18. **Leave a trail.** At the end of a session `PROGRESS-CHECKPOINT.md` says what is done, what is next and what is not pushed; `recent_updated.md` logs the work.
