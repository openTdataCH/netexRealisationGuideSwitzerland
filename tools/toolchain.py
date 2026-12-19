import argparse
import os
import shutil
from pathlib import Path

from tools.configuration import (
    DOCS_DIR,
    EXAMPLES_DIR,
    JEKYLL_CONFIG,
    JEKYLL_DEFAULT_BASE_URL,
    JEKYLL_DIR,
    SITE_DIR,
    SITE_EXAMPLES_DIR,
    SITE_SCHEMATRON_DIR,
    SITE_TABLES_DIR,
    SITE_TEMPLATES_DIR,
    SITE_XML_SNIPPETS_DIR,
    TEMPLATES_DIR,
    TEMPLATES_PREFIX,
    XSD_FILE_PATH,
)
from tools.check_links.check_links import check_markdown_links
from tools.expand_docs.expand_docs import expand_docs
from tools.md_builder.md_builder import build_markdown_tables
from tools.schematron_builder.schematron_builder import generate_all_schematrons
from tools.xml_snippets.xml_snippets import generate_all_snippets

# Resolve SITE_DIR to an absolute path for safety checks
_SITE_DIR_RESOLVED = Path(SITE_DIR).resolve()
_PROJECT_ROOT = _SITE_DIR_RESOLVED.parent


def clean(dir: str):
    """Remove and recreate a directory, with a safety guard against deleting
    paths outside the project root."""
    dir_path = Path(dir).resolve()
    # Safety guard: refuse to delete paths that are not under the project root
    # or that are the project root itself
    if dir_path == _PROJECT_ROOT or _PROJECT_ROOT not in dir_path.parents:
        raise ValueError(
            f"Refusing to delete '{dir_path}' — it is not a subdirectory of "
            f"the project root '{_PROJECT_ROOT}'"
        )
    if dir_path.exists():
        shutil.rmtree(dir_path)
    os.makedirs(dir_path, exist_ok=True)


def copy_jekyll_files():
    src = Path(JEKYLL_DIR)
    dst = Path(SITE_DIR)
    shutil.copytree(src, dst, dirs_exist_ok=True)


def apply_base_url(base_url: str):
    """
    Sets the base URL in the Jekyll config file.
    """
    if base_url is None:
        print("Failed to set base url - Base url not given.")
        return
    else:
        config_file_path = os.path.join(str(SITE_DIR), JEKYLL_CONFIG)
        if os.path.exists(config_file_path):
            # Escape the value to prevent YAML injection
            safe_url = base_url.replace("\\", "\\\\").replace('"', '\\"')
            with open(config_file_path, "a", encoding="utf-8") as f:
                f.write(f'baseurl: "{safe_url}" \n')
        else:
            print(
                f'Failed to set base url - No config file found: "{config_file_path}"'
            )


def copy_templates():
    src = Path(TEMPLATES_DIR)
    dst = Path(SITE_TEMPLATES_DIR)
    shutil.copytree(src, dst, dirs_exist_ok=True)


def copy_examples():
    """Publish the XML examples so that ./examples/... links in the pages resolve."""
    src = Path(EXAMPLES_DIR)
    dst = Path(SITE_EXAMPLES_DIR)
    if src.exists():
        shutil.copytree(src, dst, dirs_exist_ok=True)


def generate_tables():
    build_markdown_tables(TEMPLATES_DIR, SITE_TABLES_DIR, XSD_FILE_PATH)


def generate_xml_snippets():
    generate_all_snippets(TEMPLATES_DIR, SITE_XML_SNIPPETS_DIR)


def generate_schematrons():
    generate_all_schematrons(
        TEMPLATES_DIR,
        TEMPLATES_PREFIX,
        SITE_SCHEMATRON_DIR,
        XSD_FILE_PATH,
        "PublicationDelivery",
    )


def generate_docs():
    expand_docs(DOCS_DIR, SITE_DIR)


def verify_site_links():
    """Check the generated site tree for broken links and fail the build if any are found.

    Runs in raw mode: links are resolved against the generated site folder as they
    will be deployed, not against the source tree. Links to the xcore element
    documentation (not part of the automated build) are reported as skipped.
    """
    broken = check_markdown_links(SITE_DIR, raw=True, quiet=False)
    if broken:
        raise SystemExit(
            f"Link check on the generated site found {broken} broken link(s) - see output above."
        )


def main():
    parser = argparse.ArgumentParser(
        description="Runs tools in particular order to prepare the site sources."
    )
    parser.add_argument(
        "-b",
        "--base-url",
        default=JEKYLL_DEFAULT_BASE_URL,
        help=f"Base URL for the Jekyll page (Default = {JEKYLL_DEFAULT_BASE_URL})",
    )
    args = parser.parse_args()
    clean(SITE_DIR)
    copy_jekyll_files()
    apply_base_url(args.base_url)
    copy_templates()
    copy_examples()
    generate_tables()
    generate_xml_snippets()
    generate_schematrons()
    generate_docs()
    verify_site_links()


if __name__ == "__main__":
    main()
