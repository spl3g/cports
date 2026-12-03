pkgname = "sonora"
pkgver = "0.51.1"
pkgrel = 0
build_style = "cargo"
hostmakedepends = [
    "cargo-auditable",
    "cmake",
    "pkgconf",
]
makedepends = [
    "alsa-lib-devel",
    "dbus-devel",
    "fontconfig-devel",
    "freetype-devel",
    "glib-networking",
    "gstreamer-devel",
    "libx11-devel",
    "libxcb-devel",
    "libxcursor-devel",
    "libxi-devel",
    "libxkbcommon-devel",
    "rust-std",
    "sqlite-devel",
    "vulkan-loader-devel",
    "wayland-devel",
    "webkitgtk4-devel",
]
depends = [
    "gst-plugins-base",
    "gst-plugins-good",
    "webkitgtk4",
]
pkgdesc = "Native, familiar music streaming client"
license = "GPL-3.0-or-later"
url = "https://sonorahq.org"
source = (
    f"https://github.com/sonorahq/sonora/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "42f7f53fb5e58abb1077f6ef2ddcd2ee72eacb9e75c3f252a79ebcc046093bd7"


def post_prepare(self):
    from cbuild.util import cargo

    bdir = "vendor/rquickjs-sys-0.12.2/src/bindings"
    trip = self.profile.triplet
    generic = trip.replace("-chimera-", "-unknown-")
    self.cp(f"{bdir}/{generic}.rs", f"{bdir}/{trip}.rs")
    cargo.clear_vendor_checksums(self, "rquickjs-sys-0.12.2")


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "sonora"))

    self.install_file("assets/linux/sonora.desktop", "usr/share/applications")

    self.install_file(
        "assets/linux/sonora.svg",
        "usr/share/icons/hicolor/scalable/apps",
    )
    for s in [16, 24, 32, 48, 64, 128, 256, 512]:
        self.install_file(
            f"assets/linux/icons/hicolor/{s}x{s}/apps/sonora.png",
            f"usr/share/icons/hicolor/{s}x{s}/apps",
        )
