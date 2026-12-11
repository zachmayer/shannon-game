"""The paid service: a customer's own documents played as the month's game, for one payment and no login. They
pay on Stripe's page, upload text files, and get a link that draws their chart. modal/paid.py deploys it.

- site.py: the public pages: Stripe's webhook, the job page, the upload, and the chart. A job runs in a thread
  of its one container.
- job.py: one run, in memory: places in the texts, Gemma's samples there, the questions, every panel model's
  answers, the scores, and the chart's link.
- gemma.py: Gemma's samples, on a GPU, behind Modal's proxy auth.
- ask.py: the only caller of the labs' APIs, behind Modal's proxy auth, with a daily ceiling.
- link.py: the chart's link, which holds every number on the chart, and the SVG it draws.
- panel.py: the month's models.
- upload.py: an upload's bytes to texts.

No customer's text reaches a disk or a log."""

APP = "shannon-game-paid"  # the Modal app
JOBS = "shannon-game-paid-jobs"  # the modal.Dict of jobs, by the hash of their session's ID
