# Security dependency update plan

This branch raises the minimum versions for the dependencies covered by the current GitHub security alerts. The lockfile and exported requirements file should be regenerated with `uv lock` and `uv export --format requirements-txt --output-file app/requirements.txt` before merging.

Target minimums:

- aiohttp >= 3.14.3
- h11 >= 0.16.0
- orjson >= 3.11.6
- python-multipart >= 0.0.30
- starlette >= 1.3.1
- urllib3 >= 2.7.0

NiceGUI is raised to >= 3.12.0 because the reported NiceGUI path traversal fixes are supplied by the newer NiceGUI release line.
