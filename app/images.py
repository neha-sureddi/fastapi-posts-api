from dotenv import load_dotenv
from imagekitio import ImageKit
import os
import inspect
import logging

load_dotenv()

def _env_strip(name: str) -> str | None:
    val = os.getenv(name)
    return val.strip() if isinstance(val, str) and val.strip() != "" else None


def _make_imagekit():
    pub = _env_strip("IMAGEKIT_PUBLIC_KEY")
    priv = _env_strip("IMAGEKIT_PRIVATE_KEY")
    url = _env_strip("IMAGEKIT_URL")

    # Try keyword style first, then positional, then try no-arg + post-set attributes
    try:
        return ImageKit(public_key=pub, private_key=priv, url_endpoint=url)
    except TypeError:
        try:
            return ImageKit(pub, priv, url)
        except TypeError:
            # Some installations expose a different initializer; try a no-arg init and set keys if possible
            inst = ImageKit()
            if hasattr(inst, "ik_request"):
                if priv:
                    setattr(inst.ik_request, "private_key", priv)
                if pub:
                    setattr(inst.ik_request, "public_key", pub)
                if url:
                    setattr(inst.ik_request, "url_endpoint", url)
                return inst
            raise


# Initialize ImageKit if possible. If not configured/available, keep None and log a warning.
try:
    imagekit = _make_imagekit()
    logging.info("ImageKit initialized: %s", bool(imagekit))
except Exception as e:
    logging.warning("ImageKit not initialized: %s", e)
    imagekit = None
