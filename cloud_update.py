import argparse
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
PYTHON = sys.executable


def run(*parts):
    print("\n▶", " ".join(str(part) for part in parts))
    subprocess.run([str(part) for part in parts], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-dir", required=True)
    args = parser.parse_args()

    site_dir = Path(args.site_dir).resolve()
    products = site_dir / "data" / "products.json"

    if not products.exists():
        raise FileNotFoundError(products)

    os.environ["BESTDAAM_SITE_DIR"] = str(site_dir)
    os.environ["HEADLESS"] = "true"

    # Flipkart listing-page automation is disabled unless the operator has
    # verified that this source and collection method are permitted. Keeping
    # this opt-in prevents Playwright from opening merchant pages by default.
    if os.environ.get("FLIPKART_SOURCE_AUTHORIZED", "").strip().lower() != "true":
        print(
            "Flipkart browser refresh skipped: set FLIPKART_SOURCE_AUTHORIZED=true "
            "only after source permission has been verified."
        )
        run(PYTHON, "refresh_amazon_creators.py")
        return

    run(PYTHON, "hydrate_database_from_catalog.py")
    run(PYTHON, "main.py")
    run(PYTHON, "export_catalog_to_bestdaam.py")
    run(PYTHON, "refresh_amazon_creators.py")
    run(PYTHON, "apply_ekaro_api_links.py")

    if os.environ.get("SUPABASE_URL") and os.environ.get(
        "SUPABASE_SERVICE_ROLE_KEY"
    ):
        # Supabase is an optional backup copy; the website reads
        # data/products.json. A Supabase outage (for example a paused
        # project) must not stop fresh prices from being published.
        try:
            run(PYTHON, "sync_catalog_to_supabase.py")
        except subprocess.CalledProcessError as error:
            print(
                "\n::warning::Supabase sync failed "
                f"(exit {error.returncode}); website catalog is still updated."
            )
    else:
        print("\nSupabase secrets missing: catalog GitHub par safely update hoga.")


if __name__ == "__main__":
    main()
