# 13 — Kernel, Boot & Hardware

Typical tasks: identify the system, tune kernel parameters, check limits,
diagnose hardware (on-prem), inspect modules, boot issues.

---

## 1. System identification

```bash
uname -a                          # kernel version + arch
uname -r                          # kernel release only
cat /etc/os-release               # distro + version (portable way)
hostnamectl                       # hostname, OS, kernel, virtualization type ★
                                  #   "Virtualization: kvm/xen/vmware" vs bare metal
lscpu                             # CPU model, cores, sockets, NUMA, flags
arch                              # x86_64 / aarch64 (Graviton!)
uptime -s                         # up since when
systemd-detect-virt               # what hypervisor (kvm, xen, amazon, none)
sudo dmidecode -s system-product-name # hardware model / cloud instance hints
sudo dmidecode -t memory | grep -E "Size|Speed" | sort | uniq -c # DIMM inventory (on-prem)
```

**`hostnamectl` not installed?** On any system: `uname -nrm; grep PRETTY_NAME /etc/os-release` (hostname, kernel, architecture and OS name; no virtualization, chassis or machine ID lines)

## 2. Kernel parameters (sysctl)

```bash
sysctl -a 2>/dev/null | less              # everything
sysctl vm.swappiness                      # read one
sudo sysctl -w vm.swappiness=10           # set until reboot
echo "vm.swappiness=10" | sudo tee -a /etc/sysctl.d/99-tuning.conf && sudo sysctl --system # persist
sudo sysctl --system                      # reload all config files
```

Frequently-tuned parameters in incidents:
```bash
sysctl fs.file-max                        # system-wide fd limit
sysctl net.core.somaxconn                 # accept queue (listen backlog)
sysctl net.ipv4.ip_local_port_range       # ephemeral ports
sysctl net.ipv4.tcp_tw_reuse              # TIME_WAIT reuse for outbound
sysctl net.netfilter.nf_conntrack_max     # conntrack table size (exists once nf_conntrack is loaded)
sysctl vm.max_map_count                   # needed by Elasticsearch etc.
sysctl vm.overcommit_memory               # Redis wants 1
sysctl net.ipv4.ip_forward                # must be 1 on routers/NAT/K8s nodes
sysctl kernel.pid_max kernel.threads-max
```

## 3. Resource limits (ulimit)

```bash
ulimit -a                                 # limits of current shell
ulimit -n 65535                           # raise fd limit for this shell
cat /proc/1234/limits                     # limits of a RUNNING process ★ (the truth)
cat /etc/security/limits.conf ; ls /etc/security/limits.d/   # PAM limits (login sessions)
systemctl show app -p LimitNOFILE         # systemd services use unit-file limits,
                                          #   NOT limits.conf!
```

## 4. Kernel modules & drivers

```bash
lsmod                                     # loaded modules
modinfo ena                               # module details (e.g. AWS ENA NIC driver)
sudo modprobe MODULE                      # CHANGES the kernel: load it
sudo modprobe -r MODULE                   # CHANGES the kernel: unload it (refused while in use)
sudo dmesg -T | grep -i firmware          # missing firmware complaints (Alpine: doas dmesg, no -T)
ls /etc/modprobe.d/                       # blacklists/options
lspci -k                                  # PCI devices + which driver claimed each ★
lsusb                                     # USB devices
sudo lshw -short 2>/dev/null              # overall hardware summary
```

## 5. Boot & GRUB

```bash
cat /proc/cmdline                         # parameters the kernel booted with
ls /boot                                  # installed kernels (also: /boot full = failed
                                          #   kernel updates → clean old kernels)
sudo grubby --default-kernel              # RHEL: default boot kernel
grep -E "^GRUB_CMDLINE" /etc/default/grub # then: sudo update-grub / sudo grub2-mkconfig -o ...
sudo journalctl -b -1 -e                  # end of previous boot — why did it die? ★
last -x shutdown reboot | head            # clean shutdowns vs crashes
```
Crash without shutdown entry = power loss, panic, or hard hang.
Kernel crash dumps (if kdump configured): `ls /var/crash/`.

Emergency/rescue: boot with `systemd.unit=rescue.target` (or `emergency.target`)
appended to the kernel line in GRUB; single-user password reset with `init=/bin/bash`.

## 6. Hardware health (on-premise)

```bash
sensors                                   # temperatures/fans (lm-sensors)
sudo ipmitool sensor ; sudo ipmitool sel list # BMC sensors + hardware event log ★
                                          #   (ECC errors, PSU failures, fan failures)
sudo ipmitool chassis status
# CPU/memory error log (sudo apt install rasdaemon; mcelog is not in Ubuntu 24.04)
sudo ras-mc-ctl --summary ; sudo ras-mc-ctl --errors
sudo journalctl -k | grep -i "machine check" # machine-check errors (RHEL: /var/log/messages)
sudo dmesg -T | grep -iE "ecc|mce|thermal"  # Alpine: doas dmesg, no -T
sudo smartctl -a /dev/sda                 # disk health (01-storage-disk.md)
# RAID controllers (vendor tools): sudo storcli /c0 show all   (Broadcom/LSI)
#                                  sudo perccli /c0 show       (Dell PERC)
#                                  sudo ssacli ctrl all show config   (HPE)
free -h                                   # RAM the OS sees ...
sudo dmidecode -t memory | grep -E "^\s+Size:" # ... vs the DIMMs installed: less in free = failed DIMM
```

## 7. Virtualization/cloud detection oddities

```bash
systemd-detect-virt                       # "amazon"/"kvm"/"xen"/"vmware"/"none"
sudo dmesg | grep -i hypervisor
cat /sys/hypervisor/uuid 2>/dev/null      # xen-based EC2
# EC2 Nitro instances: EBS volumes appear as /dev/nvme*; map to attachment names:
sudo nvme list
sudo nvme id-ctrl -v /dev/nvme1n1 | grep -a xvd # shows the console device name (e.g. xvdf)
lsblk -o NAME,SERIAL                      # NVMe serial = EBS volume-id (vol...)
```

## 8. Core dumps & panics

```bash
sudo coredumpctl list                     # recent crashes (systemd-coredump)
sudo coredumpctl info 1234                # details incl. signal & stack
sudo coredumpctl gdb 1234                 # open the dump in gdb
ulimit -c                                 # 0 = core dumps disabled for this shell
cat /proc/sys/kernel/core_pattern         # where cores go (may pipe to systemd/apport)
sysctl kernel.panic kernel.panic_on_oops  # auto-reboot behavior after panic
```
