# script-a-mania

A curated collection of scripts, utilities, and configuration snippets that span a variety of languages and use‑cases. The goal of this project is to provide a one‑stop reference for common automation tasks, environment setup, and quick‑start examples that can be dropped into your own workflows.

## Directory Overview

| Directory | Contents | Typical Use | Notes |
|-----------|----------|-------------|-------|
| **archive_tools** | Bash helpers for packaging and archiving | Quick archive creation | Uses `tar` and `gzip` wrappers |
| **container** | Docker‑related scripts for building, running, and packaging containers | Container lifecycle tooling | Includes `run_container.sh` and `install.sh` |
| **containers** | Small container helpers (cgroups) | Lightweight container isolation | Experimental |
| **dependencies** | Installer shell scripts for runtime dependencies | Bootstrapping projects | Uses `apt`/`yum` internally |
| **devops** | Gradle build scripts and infrastructure tooling | CI/CD pipelines | Mostly Java/Gradle |
| **docker‑configs** | Prometheus and other Docker Compose templates | Observability stacks | See `prometheus_template` |
| **functional‑programming** | Bash functional helpers | Functional style scripting | Small utilities |
| **git_tools** | Git housekeeping and prune scripts | Repository maintenance | `git-prune` helper |
| **json** | Sample JSON and PHP scripts | Data handling examples | PHP usage shown |
| **miscellaneous** | Misc. utilities (Kubernetes tools, GPU setup, smart‑admin, etc.) | Ad‑hoc tasks | Diverse tools |
| **parameters** | Shell scripts demonstrating variable handling | Parameter parsing examples | `storing_values.sh` |
| **password_tools** | Password generator in Java | Password creation | Simple command line tool |
| **powershell** | Windows PowerShell utilities | Windows automation | `diskutils` folder |
| **repl** | Simple Bash REPL helper | Interactive shell | `myrepl.sh` |
| **shell_commands** | Small shell scripts (concatenation, search, shift) | Quick command snippets | Useful for learning |
| **sql_scripts** | Sample SQL scripts | Database schema changes | Example: `user_add_modify.sql` |
| **system_tools** | System‑level utilities (busybox, DHCP server scripts, swapfile managers) | Low‑level maintenance | `swapfile_manager.sh` |
| **updating_tools** | Java version upgrade scripts | Migration from Java 8 to 21 | See `java8_to_21.py` |
| **usr** | User‑level binaries (e.g., `xlsx2csv`) | CLI tools | Executables in `bin` |
| **wxPython** | Simple GUI examples | Desktop apps | Uses `wxPython` |

## How to Use

1. **Explore** – Browse the sub‑directories that interest you.
2. **Run a script** – Most scripts are self‑contained. Ensure the required interpreter (bash, python3, java, powershell) is installed.
3. **Integrate** – Copy the relevant script into your project or add a call to it from your own automation.
4. **Contribute** – Add new scripts or improve existing ones; please keep documentation minimal but clear.

## Contributing

- Fork the repository.
- Add your script in the appropriate folder.
- Update the README if you introduce a new major folder or feature.
- Submit a pull request.

## License

UNLICENSED © 2026
