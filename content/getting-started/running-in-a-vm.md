---
weight: 40
title: Running in a VM
---

_YMMV, this is not officially supported._

Read through the [libvirt Arch wiki page](https://wiki.archlinux.org/title/Libvirt) and get `libvirt`, `virsh`, and `virt-viewer` setup and installed.

```bash
# Install libvirt and qemu things.
sudo pacman -S libvirt virt-viewer qemu-common
# Add yourself to the libvirt group.
sudo usermod -a -G libvirt USER # Replace 'USER' with your username.
# Enable and start libvirtd.
systemctl enable --now libvirtd
```

Go to the [arch-boxes GitLab](https://gitlab.archlinux.org/archlinux/arch-boxes/-/packages) and download the latest Arch QEMU basic image.
You can also download via any of Arch's mirrors.

```bash
curl https://geo.mirror.pkgbuild.com/images/latest/Arch-Linux-x86_64-basic.qcow2 \
  -o ~/Downloads/arch-qemu.qcow2 # Or download wherever you want.
```

Create the VM with virsh.

```bash
# Use virt-install (included with libvirt) to install the vm from the image.
virt-install \
  --graphics spice,listen=none,gl.enable=yes,rendernode=/dev/dri/renderD128 \
  --name hypr-vm \
  --os-variant archlinux \
  --memory 2048 \
  --disk ~/Downloads/arch-qemu.qcow2 \
  --import
```

Connect with `virt-viewer`, which will open a graphical session on the TTY.
The default login is `arch` for both the user and its password.

> [!WARNING]
> Make sure the `--attach` flag is used, enabling virgl makes it so that we had to disable listen.
> This means that we can't make a direct TCP/UNIX socket connection to the remote display.
> `--attach` asks libvirt to provide a pre-connected socket to the display.\*

```sh
virt-viewer --attach hypr-vm
```

Finally, on the guest, follow the [installation](../installation) instructions for either installing from packages or [building manually](../installation#manual-build).

> [!WARNING]
> Make sure you install `mesa` as the OpenGL driver.
> The virgl drivers are included in `mesa`.
