# Delivery and operations

**Open for:** building and deploying reliably, observing production, or planning rollback and recovery.

**Know first:** [Rollouts](../topics/delivery-and-operations.md#reversible-rollouts) · [Compatible migrations](../topics/delivery-and-operations.md#compatible-migrations) · [Restore confidence](../topics/delivery-and-operations.md#restore-confidence).

**Agent:** Prefer the project's existing deploy path. Name the artifact, release target, health signal, rollback condition, and impact on data. Exercise the normal deploy and recovery paths in a safe environment before changing production.

## Build and release

| Open | Reach for it when |
| --- | --- |
| [GitHub Actions](https://docs.github.com/en/actions) | Using the repository's CI platform instead of scripting a new runner. |
| [Docker build best practices](https://docs.docker.com/build/building/best-practices/) | Building smaller images with deliberate cache and dependency boundaries. |
| [Compose Specification](https://compose-spec.github.io/compose-spec/spec.html) | Modeling local or single-host services; check implementation support. |
| [GitHub Pages](https://docs.github.com/en/pages) | Publishing static docs or a static site; there is no backend runtime. |
| [systemd service units](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | Running a service on a Linux host with systemd already in use. |
| [Caddy](https://caddyserver.com/docs/) | Configuring a reverse proxy or static server with managed HTTPS. |
| [OpenTofu](https://opentofu.org/docs/) | Managing infrastructure as code when the project needs declarative provisioning. |
| [Kubernetes probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) | Choosing health signals in an existing Kubernetes deployment. |

## Observe and recover

| Open | Reach for it when |
| --- | --- |
| [OpenTelemetry](https://opentelemetry.io/docs/) | Producing consistent traces, metrics, and logs without committing to one backend. |
| [Prometheus](https://prometheus.io/docs/introduction/overview/) | Scraping and querying metrics with bounded labels and actionable alerts. |
| [Google SRE Books](https://sre.google/books/) | Setting service objectives or studying incident response and operational trade-offs. |
| [restic](https://restic.readthedocs.io/en/stable/) | Choosing encrypted file backups with a testable restore path. |
