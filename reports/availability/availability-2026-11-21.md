# Command availability report, 2026-11-21

| System | Image | Check | Shell | Date |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 LTS | ubuntu-24.04-server-cloudimg-amd64.img | gpg-detached | bash | 2026-11-21 |
| Debian 12 (bookworm) | debian-12-genericcloud-amd64-20261117-2665.qcow2 | https-sums | bash | 2026-11-21 |
| Rocky Linux 9.9 | Rocky-9-GenericCloud-Base-9.9-20261112.0.x86_64.qcow2 | gpg-detached | bash | 2026-11-21 |
| Fedora 45 Cloud | Fedora-Cloud-Base-Generic-45-1.4.x86_64.qcow2 | gpg-clearsign | bash | 2026-11-21 |
| Alpine Linux 3.24.4 | alpine-3.24.4-x86_64-tiny-r0.qcow2 | gpg-image | busybox | 2026-11-21 |

## Totals

| System | present | name clash | needs install | extra repository | bash builtin | vendor or other | not packaged | not probed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ubuntu 24.04 LTS | 317 | 0 | 180 | 0 | 0 | 49 | 20 | 0 |
| Debian 12 (bookworm) | 262 | 0 | 232 | 2 | 0 | 49 | 21 | 0 |
| Rocky Linux 9.9 | 275 | 1 | 130 | 50 | 0 | 51 | 59 | 0 |
| Fedora 45 Cloud | 268 | 0 | 195 | 0 | 0 | 46 | 57 | 0 |
| Alpine Linux 3.24.4 | 184 | 0 | 255 | 0 | 5 | 39 | 83 | 0 |

## Name clashes

| Name | System | Status | Reason |
| --- | --- | --- | --- |
| packer | rocky-9 | clash:vendor | /usr/sbin/packer is cracklib's dictionary tool (cracklib-dicts); HashiCorp Packer comes from HashiCorp's repo |

## Not on every system, by module

### `01-storage-disk.md`

- `blkid`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `fdisk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`
- `fsck`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`
- `hdparm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:hdparm`; `Rocky Linux 9.9` `pkg:hdparm`; `Fedora 45 Cloud` `pkg:hdparm`; `Alpine Linux 3.24.4` `pkg:hdparm`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iotop`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `pkg:iotop`; `Fedora 45 Cloud` `pkg:iotop-c`; `Alpine Linux 3.24.4` `pkg:iotop`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `lvdisplay`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `lvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `mdadm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mdadm`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:mdadm`; `Alpine Linux 3.24.4` `pkg:mdadm`
- `ncdu`: `Ubuntu 24.04 LTS` `pkg:ncdu`; `Debian 12 (bookworm)` `pkg:ncdu`; `Rocky Linux 9.9` `extra:epel:ncdu`; `Fedora 45 Cloud` `pkg:ncdu`; `Alpine Linux 3.24.4` `pkg:ncdu`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `nvme`: `Ubuntu 24.04 LTS` `pkg:nvme-cli`; `Debian 12 (bookworm)` `pkg:nvme-cli`; `Rocky Linux 9.9` `pkg:nvme-cli`; `Fedora 45 Cloud` `pkg:nvme-cli`; `Alpine Linux 3.24.4` `y`
- `parted`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:parted`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:parted`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `pvcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `pvdisplay`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `pvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `resize2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `showmount`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `tune2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `vgdisplay`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `vgextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `xfs_growfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs-extra`
- `xfs_repair`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs`

### `02-network.md`

- `arp`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`
- `ifconfig`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `iftop`: `Ubuntu 24.04 LTS` `pkg:iftop`; `Debian 12 (bookworm)` `pkg:iftop`; `Rocky Linux 9.9` `extra:epel:iftop`; `Fedora 45 Cloud` `pkg:iftop`; `Alpine Linux 3.24.4` `pkg:iftop`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nload`: `Ubuntu 24.04 LTS` `pkg:nload`; `Debian 12 (bookworm)` `pkg:nload`; `Rocky Linux 9.9` `extra:epel:nload`; `Fedora 45 Cloud` `pkg:nload`; `Alpine Linux 3.24.4` `pkg:nload`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `nmcli`: `Ubuntu 24.04 LTS` `pkg:network-manager`; `Debian 12 (bookworm)` `pkg:network-manager`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:networkmanager-cli`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `telnet`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:inetutils-telnet`; `Rocky Linux 9.9` `pkg:telnet`; `Fedora 45 Cloud` `pkg:telnet`; `Alpine Linux 3.24.4` `pkg:inetutils-telnet`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `traceroute`: `Ubuntu 24.04 LTS` `pkg:traceroute`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:traceroute`; `Fedora 45 Cloud` `pkg:traceroute`; `Alpine Linux 3.24.4` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`

### `03-cpu-performance.md`

- `htop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:htop`; `Rocky Linux 9.9` `extra:epel:htop`; `Fedora 45 Cloud` `pkg:htop`; `Alpine Linux 3.24.4` `pkg:htop`
- `lscpu`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lscpu`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `perf`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-perf`; `Rocky Linux 9.9` `pkg:perf`; `Fedora 45 Cloud` `pkg:perf`; `Alpine Linux 3.24.4` `pkg:perf`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `turbostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-cpupower`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:kernel-tools`; `Alpine Linux 3.24.4` `pkg:cpupower`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`

### `04-memory.md`

- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `numactl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`
- `numastat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `slabtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `smem`: `Ubuntu 24.04 LTS` `pkg:smem`; `Debian 12 (bookworm)` `pkg:smem`; `Rocky Linux 9.9` `extra:epel:smem`; `Fedora 45 Cloud` `pkg:smem`; `Alpine Linux 3.24.4` `-`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`

### `05-processes.md`

- `disown`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`
- `gdb`: `Ubuntu 24.04 LTS` `pkg:gdb`; `Debian 12 (bookworm)` `pkg:gdb`; `Rocky Linux 9.9` `pkg:gdb`; `Fedora 45 Cloud` `pkg:gdb`; `Alpine Linux 3.24.4` `pkg:gdb`
- `jstack`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `ltrace`: `Ubuntu 24.04 LTS` `pkg:ltrace`; `Debian 12 (bookworm)` `pkg:ltrace`; `Rocky Linux 9.9` `pkg:ltrace`; `Fedora 45 Cloud` `pkg:ltrace`; `Alpine Linux 3.24.4` `pkg:ltrace`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `tmux`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:tmux`; `Rocky Linux 9.9` `pkg:tmux`; `Fedora 45 Cloud` `pkg:tmux`; `Alpine Linux 3.24.4` `pkg:tmux`

### `06-logs-journal.md`

- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `logrotate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:logrotate`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:logrotate`
- `multitail`: `Ubuntu 24.04 LTS` `pkg:multitail`; `Debian 12 (bookworm)` `pkg:multitail`; `Rocky Linux 9.9` `extra:epel:multitail`; `Fedora 45 Cloud` `pkg:multitail`; `Alpine Linux 3.24.4` `pkg:multitail`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`
- `zless`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `07-services-systemd.md`

- `chkconfig`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `pkg:chkconfig`; `Fedora 45 Cloud` `pkg:chkconfig`; `Alpine Linux 3.24.4` `-`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `service`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `08-dns.md`

- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `host`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `named-checkconf`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`
- `named-checkzone`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rndc`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`

### `09-ssh-remote-access.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `10-users-permissions-security.md`

- `aa-complain`: `Ubuntu 24.04 LTS` `pkg:apparmor-utils`; `Debian 12 (bookworm)` `pkg:apparmor-utils`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`
- `aa-status`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`
- `audit2why`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`
- `auditctl`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `aureport`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `chage`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `chcon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `debsums`: `Ubuntu 24.04 LTS` `pkg:debsums`; `Debian 12 (bookworm)` `pkg:debsums`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `faillock`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:linux-pam`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`
- `getfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`
- `getsebool`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `lastb`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-login`
- `lastlog`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:shadow-login`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `pam_tally2`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `restorecon`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`
- `sestatus`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `setenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`
- `setfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`
- `setsebool`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `visudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `w`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`

### `11-packages.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-key`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `checkrestart`: `Ubuntu 24.04 LTS` `pkg:debian-goodies`; `Debian 12 (bookworm)` `pkg:debian-goodies`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `ldconfig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `needs-restarting`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:dnf-utils`; `Alpine Linux 3.24.4` `-`
- `package-cleanup`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:dnf-utils`; `Alpine Linux 3.24.4` `-`
- `pip`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`
- `which`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `pkg:which`; `Alpine Linux 3.24.4` `bb`

### `12-time-ntp.md`

- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `chronyd`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `hwclock`: `Ubuntu 24.04 LTS` `pkg:util-linux-extra`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `ntpdate`: `Ubuntu 24.04 LTS` `pkg:ntpsec-ntpdate`; `Debian 12 (bookworm)` `pkg:ntpsec-ntpdate`; `Rocky Linux 9.9` `extra:epel:ntpsec`; `Fedora 45 Cloud` `pkg:ntpsec`; `Alpine Linux 3.24.4` `-`
- `ntpq`: `Ubuntu 24.04 LTS` `pkg:ntpsec`; `Debian 12 (bookworm)` `pkg:ntpsec`; `Rocky Linux 9.9` `extra:epel:ntpsec`; `Fedora 45 Cloud` `pkg:ntpsec`; `Alpine Linux 3.24.4` `pkg:ntpsec`
- `ntpstat`: `Ubuntu 24.04 LTS` `pkg:ntpstat`; `Debian 12 (bookworm)` `pkg:ntpstat`; `Rocky Linux 9.9` `pkg:ntpstat`; `Fedora 45 Cloud` `pkg:ntpstat`; `Alpine Linux 3.24.4` `-`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `13-kernel-system.md`

- `coredumpctl`: `Ubuntu 24.04 LTS` `pkg:systemd-coredump`; `Debian 12 (bookworm)` `pkg:systemd-coredump`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `dmidecode`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:dmidecode`; `Rocky Linux 9.9` `pkg:dmidecode`; `Fedora 45 Cloud` `pkg:dmidecode`; `Alpine Linux 3.24.4` `pkg:dmidecode`
- `grubby`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ipmitool`: `Ubuntu 24.04 LTS` `pkg:ipmitool`; `Debian 12 (bookworm)` `pkg:ipmitool`; `Rocky Linux 9.9` `pkg:ipmitool`; `Fedora 45 Cloud` `pkg:ipmitool`; `Alpine Linux 3.24.4` `pkg:ipmitool`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `lscpu`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lscpu`
- `lshw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lshw`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:lshw`; `Alpine Linux 3.24.4` `pkg:lshw`
- `lspci`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:pciutils`; `Fedora 45 Cloud` `pkg:pciutils`; `Alpine Linux 3.24.4` `pkg:pciutils`
- `lsusb`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:usbutils`; `Rocky Linux 9.9` `pkg:usbutils`; `Fedora 45 Cloud` `pkg:usbutils`; `Alpine Linux 3.24.4` `bb`
- `modinfo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `nvme`: `Ubuntu 24.04 LTS` `pkg:nvme-cli`; `Debian 12 (bookworm)` `pkg:nvme-cli`; `Rocky Linux 9.9` `pkg:nvme-cli`; `Fedora 45 Cloud` `pkg:nvme-cli`; `Alpine Linux 3.24.4` `y`
- `sensors`: `Ubuntu 24.04 LTS` `pkg:lm-sensors`; `Debian 12 (bookworm)` `pkg:lm-sensors`; `Rocky Linux 9.9` `pkg:lm_sensors`; `Fedora 45 Cloud` `pkg:lm_sensors`; `Alpine Linux 3.24.4` `pkg:lm-sensors`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-detect-virt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `14-docker-containers.md`

- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `ctr`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd-ctr`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `15-kubernetes.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `16-aws-cloud.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `file`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:file`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `resize2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `xfs_growfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs-extra`

### `17-windows.md`

- `arp`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `shutdown`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `18-web-http-tls.md`

- `ab`: `Ubuntu 24.04 LTS` `pkg:apache2-utils`; `Debian 12 (bookworm)` `pkg:apache2-utils`; `Rocky Linux 9.9` `pkg:httpd-tools`; `Fedora 45 Cloud` `pkg:httpd-tools`; `Alpine Linux 3.24.4` `pkg:apache2-utils`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `websocat`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:websocat`
- `wrk`: `Ubuntu 24.04 LTS` `pkg:wrk`; `Debian 12 (bookworm)` `pkg:wrk`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:wrk`

### `19-cheatsheet.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`

### `20-macos.md`

- `htop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:htop`; `Rocky Linux 9.9` `extra:epel:htop`; `Fedora 45 Cloud` `pkg:htop`; `Alpine Linux 3.24.4` `pkg:htop`
- `ifconfig`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `ncdu`: `Ubuntu 24.04 LTS` `pkg:ncdu`; `Debian 12 (bookworm)` `pkg:ncdu`; `Rocky Linux 9.9` `extra:epel:ncdu`; `Fedora 45 Cloud` `pkg:ncdu`; `Alpine Linux 3.24.4` `pkg:ncdu`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `traceroute`: `Ubuntu 24.04 LTS` `pkg:traceroute`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:traceroute`; `Fedora 45 Cloud` `pkg:traceroute`; `Alpine Linux 3.24.4` `y`

### `21-case-apache-443-dokploy.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apache2`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `iptables-save`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `lsb_release`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:lsb_release`; `Fedora 45 Cloud` `pkg:lsb_release`; `Alpine Linux 3.24.4` `pkg:lsb-release-minimal`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mysqldump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `script`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:util-linux-script`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`

### `22-playbook-ports-inventory.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `auditctl`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `cilium-dbg`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `declare`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `getcap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-getcap`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `iptables-save`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `ipvsadm`: `Ubuntu 24.04 LTS` `pkg:ipvsadm`; `Debian 12 (bookworm)` `pkg:ipvsadm`; `Rocky Linux 9.9` `pkg:ipvsadm`; `Fedora 45 Cloud` `pkg:ipvsadm`; `Alpine Linux 3.24.4` `pkg:ipvsadm`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsns`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `pm2`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `podman`: `Ubuntu 24.04 LTS` `pkg:podman`; `Debian 12 (bookworm)` `pkg:podman`; `Rocky Linux 9.9` `pkg:podman`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:podman`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `23-playbook-slow-system.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `atop`: `Ubuntu 24.04 LTS` `pkg:atop`; `Debian 12 (bookworm)` `pkg:atop`; `Rocky Linux 9.9` `extra:epel:atop`; `Fedora 45 Cloud` `pkg:atop`; `Alpine Linux 3.24.4` `pkg:atop`
- `atopsar`: `Ubuntu 24.04 LTS` `pkg:atop`; `Debian 12 (bookworm)` `pkg:atop`; `Rocky Linux 9.9` `extra:epel:atop`; `Fedora 45 Cloud` `pkg:atop`; `Alpine Linux 3.24.4` `pkg:atop`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `cpupower`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-cpupower`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:kernel-tools`; `Alpine Linux 3.24.4` `pkg:cpupower`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`
- `e4defrag`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `execsnoop-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `exportfs`: `Ubuntu 24.04 LTS` `pkg:nfs-kernel-server`; `Debian 12 (bookworm)` `pkg:nfs-kernel-server`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`
- `htop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:htop`; `Rocky Linux 9.9` `extra:epel:htop`; `Fedora 45 Cloud` `pkg:htop`; `Alpine Linux 3.24.4` `pkg:htop`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iotop`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `pkg:iotop`; `Fedora 45 Cloud` `pkg:iotop-c`; `Alpine Linux 3.24.4` `pkg:iotop`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`
- `ipmitool`: `Ubuntu 24.04 LTS` `pkg:ipmitool`; `Debian 12 (bookworm)` `pkg:ipmitool`; `Rocky Linux 9.9` `pkg:ipmitool`; `Fedora 45 Cloud` `pkg:ipmitool`; `Alpine Linux 3.24.4` `pkg:ipmitool`
- `jcmd`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `jstack`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`
- `jstat`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `lslocks`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `ltrace`: `Ubuntu 24.04 LTS` `pkg:ltrace`; `Debian 12 (bookworm)` `pkg:ltrace`; `Rocky Linux 9.9` `pkg:ltrace`; `Fedora 45 Cloud` `pkg:ltrace`; `Alpine Linux 3.24.4` `pkg:ltrace`
- `mdadm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mdadm`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:mdadm`; `Alpine Linux 3.24.4` `pkg:mdadm`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nano`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:nano`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nano`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `numactl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`
- `numastat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`
- `offcputime-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `perf`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-perf`; `Rocky Linux 9.9` `pkg:perf`; `Fedora 45 Cloud` `pkg:perf`; `Alpine Linux 3.24.4` `pkg:perf`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `promtool`: `Ubuntu 24.04 LTS` `pkg:prometheus`; `Debian 12 (bookworm)` `pkg:prometheus`; `Rocky Linux 9.9` `extra:epel:prometheus`; `Fedora 45 Cloud` `pkg:prometheus`; `Alpine Linux 3.24.4` `pkg:prometheus`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `run-parts`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:crontabs`; `Alpine Linux 3.24.4` `bb`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `sensors`: `Ubuntu 24.04 LTS` `pkg:lm-sensors`; `Debian 12 (bookworm)` `pkg:lm-sensors`; `Rocky Linux 9.9` `pkg:lm_sensors`; `Fedora 45 Cloud` `pkg:lm_sensors`; `Alpine Linux 3.24.4` `pkg:lm-sensors`
- `slabtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `smem`: `Ubuntu 24.04 LTS` `pkg:smem`; `Debian 12 (bookworm)` `pkg:smem`; `Rocky Linux 9.9` `extra:epel:smem`; `Fedora 45 Cloud` `pkg:smem`; `Alpine Linux 3.24.4` `-`
- `sqlcmd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `stress-ng`: `Ubuntu 24.04 LTS` `pkg:stress-ng`; `Debian 12 (bookworm)` `pkg:stress-ng`; `Rocky Linux 9.9` `pkg:stress-ng`; `Fedora 45 Cloud` `pkg:stress-ng`; `Alpine Linux 3.24.4` `pkg:stress-ng`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `turbostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-cpupower`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:kernel-tools`; `Alpine Linux 3.24.4` `pkg:cpupower`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `xfs_db`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs-extra`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `24-playbook-network-speed.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`
- `iftop`: `Ubuntu 24.04 LTS` `pkg:iftop`; `Debian 12 (bookworm)` `pkg:iftop`; `Rocky Linux 9.9` `extra:epel:iftop`; `Fedora 45 Cloud` `pkg:iftop`; `Alpine Linux 3.24.4` `pkg:iftop`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `iw`: `Ubuntu 24.04 LTS` `pkg:iw`; `Debian 12 (bookworm)` `pkg:iw`; `Rocky Linux 9.9` `pkg:iw`; `Fedora 45 Cloud` `pkg:iw`; `Alpine Linux 3.24.4` `pkg:iw`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lspci`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:pciutils`; `Fedora 45 Cloud` `pkg:pciutils`; `Alpine Linux 3.24.4` `pkg:pciutils`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`
- `nano`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:nano`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nano`
- `nethogs`: `Ubuntu 24.04 LTS` `pkg:nethogs`; `Debian 12 (bookworm)` `pkg:nethogs`; `Rocky Linux 9.9` `extra:epel:nethogs`; `Fedora 45 Cloud` `pkg:nethogs`; `Alpine Linux 3.24.4` `pkg:nethogs`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nload`: `Ubuntu 24.04 LTS` `pkg:nload`; `Debian 12 (bookworm)` `pkg:nload`; `Rocky Linux 9.9` `extra:epel:nload`; `Fedora 45 Cloud` `pkg:nload`; `Alpine Linux 3.24.4` `pkg:nload`
- `nmcli`: `Ubuntu 24.04 LTS` `pkg:network-manager`; `Debian 12 (bookworm)` `pkg:network-manager`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:networkmanager-cli`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-detect-virt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vnstat`: `Ubuntu 24.04 LTS` `pkg:vnstat`; `Debian 12 (bookworm)` `pkg:vnstat`; `Rocky Linux 9.9` `extra:epel:vnstat`; `Fedora 45 Cloud` `pkg:vnstat`; `Alpine Linux 3.24.4` `pkg:vnstat`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`

### `25-playbook-site-down.md`

- `a2dismod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`
- `mysqladmin`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pg_isready`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `php-fpm8.3`: `Ubuntu 24.04 LTS` `pkg:php8.3-fpm`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `script`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:util-linux-script`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`

### `26-playbook-containers-k8s.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `containerd`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `numfmt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:coreutils`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-alternatives`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`

### `27-learn-linux.md`

- `aa-status`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`
- `adduser`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `atq`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `blkid`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `chage`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `fdisk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `file`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:file`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`
- `getfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `groupadd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`
- `logrotate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:logrotate`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:logrotate`
- `losetup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `lsinitramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `lsns`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `lvcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `lvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `man`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:man-db`
- `mapfile`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`
- `mkfs.ext4`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `modinfo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `multipass`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `numfmt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:coreutils`
- `parted`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:parted`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:parted`
- `pvcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `pvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `restorecon`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `run-parts`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:crontabs`; `Alpine Linux 3.24.4` `bb`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`
- `setfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`
- `shellcheck`: `Ubuntu 24.04 LTS` `pkg:shellcheck`; `Debian 12 (bookworm)` `pkg:shellcheck`; `Rocky Linux 9.9` `extra:epel:ShellCheck`; `Fedora 45 Cloud` `pkg:ShellCheck`; `Alpine Linux 3.24.4` `pkg:shellcheck`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-cgls`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-delta`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `taskset`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `tune2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `unattended-upgrade`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `vgcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `vgextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `visudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `28-learn-networking.md`

- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `bridge`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`
- `ipcalc`: `Ubuntu 24.04 LTS` `pkg:ipcalc`; `Debian 12 (bookworm)` `pkg:ipcalc`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ipcalc`; `Alpine Linux 3.24.4` `bb`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `tshark`: `Ubuntu 24.04 LTS` `pkg:tshark`; `Debian 12 (bookworm)` `pkg:tshark`; `Rocky Linux 9.9` `pkg:wireshark-cli`; `Fedora 45 Cloud` `pkg:wireshark-cli`; `Alpine Linux 3.24.4` `pkg:tshark`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`

### `29-learn-webservers-proxies.md`

- `a2dismod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2query`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `ab`: `Ubuntu 24.04 LTS` `pkg:apache2-utils`; `Debian 12 (bookworm)` `pkg:apache2-utils`; `Rocky Linux 9.9` `pkg:httpd-tools`; `Fedora 45 Cloud` `pkg:httpd-tools`; `Alpine Linux 3.24.4` `pkg:apache2-utils`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `haproxy`: `Ubuntu 24.04 LTS` `pkg:haproxy`; `Debian 12 (bookworm)` `pkg:haproxy`; `Rocky Linux 9.9` `pkg:haproxy`; `Fedora 45 Cloud` `pkg:haproxy`; `Alpine Linux 3.24.4` `pkg:haproxy`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `shopt`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`
- `socat`: `Ubuntu 24.04 LTS` `pkg:socat`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:socat`; `Fedora 45 Cloud` `pkg:socat`; `Alpine Linux 3.24.4` `pkg:socat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tshark`: `Ubuntu 24.04 LTS` `pkg:tshark`; `Debian 12 (bookworm)` `pkg:tshark`; `Rocky Linux 9.9` `pkg:wireshark-cli`; `Fedora 45 Cloud` `pkg:wireshark-cli`; `Alpine Linux 3.24.4` `pkg:tshark`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`

### `30-learn-docker.md`

- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `bridge`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `capsh`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-utils`
- `cosign`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:cosign`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`
- `dockerd-rootless-setuptool.sh`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:moby-engine-rootless-extras`; `Alpine Linux 3.24.4` `-`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `file`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:file`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`
- `lsns`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `machinectl`: `Ubuntu 24.04 LTS` `pkg:systemd-container`; `Debian 12 (bookworm)` `pkg:systemd-container`; `Rocky Linux 9.9` `pkg:systemd-container`; `Fedora 45 Cloud` `pkg:systemd-container`; `Alpine Linux 3.24.4` `-`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `php`: `Ubuntu 24.04 LTS` `pkg:php8.3-cli`; `Debian 12 (bookworm)` `pkg:php8.2-cli`; `Rocky Linux 9.9` `pkg:php-cli`; `Fedora 45 Cloud` `pkg:php-cli`; `Alpine Linux 3.24.4` `pkg:php85`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-detect-virt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`

### `31-learn-kubernetes.md`

- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `containerd`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `ctr`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd-ctr`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `etcdctl`: `Ubuntu 24.04 LTS` `pkg:etcd-client`; `Debian 12 (bookworm)` `pkg:etcd-client`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:etcd-ctl`
- `etcdutl`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `gpg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:gpg`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gpg`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `iptables-save`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `strings`: `Ubuntu 24.04 LTS` `pkg:binutils`; `Debian 12 (bookworm)` `pkg:binutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:binutils`; `Alpine Linux 3.24.4` `bb`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapoff`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vim`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:vim-enhanced`; `Fedora 45 Cloud` `pkg:vim-enhanced`; `Alpine Linux 3.24.4` `pkg:vim`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`

### `32-learn-performance-observability.md`

- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `biolatency-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `biosnoop-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `execsnoop-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `fincore`: `Ubuntu 24.04 LTS` `pkg:util-linux-extra`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `hey`: `Ubuntu 24.04 LTS` `pkg:hey`; `Debian 12 (bookworm)` `pkg:hey`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:hey`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iotop-c`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`
- `java`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jre-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jre-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-headless`; `Alpine Linux 3.24.4` `pkg:openjdk21-jre-headless`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `jstack`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`
- `jstat`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`
- `k6`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsb_release`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:lsb_release`; `Fedora 45 Cloud` `pkg:lsb_release`; `Alpine Linux 3.24.4` `pkg:lsb-release-minimal`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `lscpu`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lscpu`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `mysqldumpslow`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql-server`; `Fedora 45 Cloud` `pkg:mysql-server`; `Alpine Linux 3.24.4` `pkg:mariadb-client-perl`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `node`: `Ubuntu 24.04 LTS` `pkg:nodejs`; `Debian 12 (bookworm)` `pkg:nodejs`; `Rocky Linux 9.9` `pkg:nodejs`; `Fedora 45 Cloud` `pkg:nodejs`; `Alpine Linux 3.24.4` `pkg:nodejs`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `nvme`: `Ubuntu 24.04 LTS` `pkg:nvme-cli`; `Debian 12 (bookworm)` `pkg:nvme-cli`; `Rocky Linux 9.9` `pkg:nvme-cli`; `Fedora 45 Cloud` `pkg:nvme-cli`; `Alpine Linux 3.24.4` `y`
- `offcputime-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `opentelemetry-bootstrap`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `opentelemetry-instrument`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `perf`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-perf`; `Rocky Linux 9.9` `pkg:perf`; `Fedora 45 Cloud` `pkg:perf`; `Alpine Linux 3.24.4` `pkg:perf`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `pip`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`
- `promtool`: `Ubuntu 24.04 LTS` `pkg:prometheus`; `Debian 12 (bookworm)` `pkg:prometheus`; `Rocky Linux 9.9` `extra:epel:prometheus`; `Fedora 45 Cloud` `pkg:prometheus`; `Alpine Linux 3.24.4` `pkg:prometheus`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `reboot`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `runqlat-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `smem`: `Ubuntu 24.04 LTS` `pkg:smem`; `Debian 12 (bookworm)` `pkg:smem`; `Rocky Linux 9.9` `extra:epel:smem`; `Fedora 45 Cloud` `pkg:smem`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`
- `stress-ng`: `Ubuntu 24.04 LTS` `pkg:stress-ng`; `Debian 12 (bookworm)` `pkg:stress-ng`; `Rocky Linux 9.9` `pkg:stress-ng`; `Fedora 45 Cloud` `pkg:stress-ng`; `Alpine Linux 3.24.4` `pkg:stress-ng`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysbench`: `Ubuntu 24.04 LTS` `pkg:sysbench`; `Debian 12 (bookworm)` `pkg:sysbench`; `Rocky Linux 9.9` `extra:epel:sysbench`; `Fedora 45 Cloud` `pkg:sysbench`; `Alpine Linux 3.24.4` `pkg:sysbench`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `taskset`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`
- `tcpretrans-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `wrk`: `Ubuntu 24.04 LTS` `pkg:wrk`; `Debian 12 (bookworm)` `pkg:wrk`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:wrk`

### `33-learn-cicd-iac-sre.md`

- `age-keygen`: `Ubuntu 24.04 LTS` `pkg:age`; `Debian 12 (bookworm)` `pkg:age`; `Rocky Linux 9.9` `extra:epel:age`; `Fedora 45 Cloud` `pkg:age`; `Alpine Linux 3.24.4` `pkg:age`
- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`
- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-inventory`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-vault`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `gitlab-runner`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:gitlab-runner`
- `gitleaks`: `Ubuntu 24.04 LTS` `pkg:gitleaks`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:gitleaks`; `Alpine Linux 3.24.4` `vendor`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `pip`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pytest`: `Ubuntu 24.04 LTS` `pkg:python3-pytest`; `Debian 12 (bookworm)` `pkg:python3-pytest`; `Rocky Linux 9.9` `pkg:python3-pytest`; `Fedora 45 Cloud` `pkg:python3-pytest`; `Alpine Linux 3.24.4` `pkg:py3-pytest`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `script`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:util-linux-script`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `service`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `sops`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:sops`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `vault`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `yq`: `Ubuntu 24.04 LTS` `pkg:yq`; `Debian 12 (bookworm)` `pkg:yq`; `Rocky Linux 9.9` `extra:epel:yq`; `Fedora 45 Cloud` `pkg:yq`; `Alpine Linux 3.24.4` `pkg:yq-go`

### `35-deployment-patterns.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`
- `httpd`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mariadb-dump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mariadb`; `Fedora 45 Cloud` `pkg:mariadb`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `node`: `Ubuntu 24.04 LTS` `pkg:nodejs`; `Debian 12 (bookworm)` `pkg:nodejs`; `Rocky Linux 9.9` `pkg:nodejs`; `Fedora 45 Cloud` `pkg:nodejs`; `Alpine Linux 3.24.4` `pkg:nodejs`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `php-fpm8.3`: `Ubuntu 24.04 LTS` `pkg:php8.3-fpm`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`

### `36-learn-cloud-aws.md`

- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swanctl`: `Ubuntu 24.04 LTS` `pkg:strongswan-swanctl`; `Debian 12 (bookworm)` `pkg:strongswan-swanctl`; `Rocky Linux 9.9` `extra:epel:strongswan`; `Fedora 45 Cloud` `pkg:strongswan`; `Alpine Linux 3.24.4` `pkg:strongswan`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`

### `37-learn-security-devsecops.md`

- `aa-status`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`
- `adduser`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `age-keygen`: `Ubuntu 24.04 LTS` `pkg:age`; `Debian 12 (bookworm)` `pkg:age`; `Rocky Linux 9.9` `extra:epel:age`; `Fedora 45 Cloud` `pkg:age`; `Alpine Linux 3.24.4` `pkg:age`
- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-vault`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-config`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `at`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`
- `atq`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`
- `atrm`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`
- `auditctl`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `augenrules`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `aureport`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `canonical-livepatch`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `capsh`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-utils`
- `chage`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `cosign`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:cosign`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dockerd-rootless-setuptool.sh`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:moby-engine-rootless-extras`; `Alpine Linux 3.24.4` `-`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `dpkg-query`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `etcdctl`: `Ubuntu 24.04 LTS` `pkg:etcd-client`; `Debian 12 (bookworm)` `pkg:etcd-client`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:etcd-ctl`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `getcap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-getcap`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `gitleaks`: `Ubuntu 24.04 LTS` `pkg:gitleaks`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:gitleaks`; `Alpine Linux 3.24.4` `vendor`
- `glab`: `Ubuntu 24.04 LTS` `pkg:glab`; `Debian 12 (bookworm)` `pkg:glab`; `Rocky Linux 9.9` `extra:epel:glab`; `Fedora 45 Cloud` `pkg:glab`; `Alpine Linux 3.24.4` `pkg:glab`
- `gpasswd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `groupadd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lastlog`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:shadow-login`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`
- `lsb_release`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:lsb_release`; `Fedora 45 Cloud` `pkg:lsb_release`; `Alpine Linux 3.24.4` `pkg:lsb-release-minimal`
- `lynis`: `Ubuntu 24.04 LTS` `pkg:lynis`; `Debian 12 (bookworm)` `pkg:lynis`; `Rocky Linux 9.9` `extra:epel:lynis`; `Fedora 45 Cloud` `pkg:lynis`; `Alpine Linux 3.24.4` `-`
- `needrestart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:needrestart`; `Rocky Linux 9.9` `extra:epel:needrestart`; `Fedora 45 Cloud` `pkg:needrestart`; `Alpine Linux 3.24.4` `-`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `npm`: `Ubuntu 24.04 LTS` `pkg:npm`; `Debian 12 (bookworm)` `pkg:npm`; `Rocky Linux 9.9` `pkg:npm`; `Fedora 45 Cloud` `pkg:nodejs-npm`; `Alpine Linux 3.24.4` `pkg:npm`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pip-audit`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pro`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `sops`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:sops`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `syft`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:syft`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `unattended-upgrade`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `vault`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `visudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `38-learn-databases-ops.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dropdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `mysqlbinlog`: `Ubuntu 24.04 LTS` `pkg:mariadb-server`; `Debian 12 (bookworm)` `pkg:mariadb-server`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb`
- `mysqldump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `patronictl`: `Ubuntu 24.04 LTS` `pkg:patroni`; `Debian 12 (bookworm)` `pkg:patroni`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pg_basebackup`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql-server`; `Fedora 45 Cloud` `pkg:postgresql-server`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_createcluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pg_ctlcluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pg_dropcluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_dumpall`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_isready`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_lsclusters`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_upgradecluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pgbench`: `Ubuntu 24.04 LTS` `pkg:postgresql`; `Debian 12 (bookworm)` `pkg:postgresql`; `Rocky Linux 9.9` `pkg:postgresql-contrib`; `Fedora 45 Cloud` `pkg:postgresql-contrib`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `promtool`: `Ubuntu 24.04 LTS` `pkg:prometheus`; `Debian 12 (bookworm)` `pkg:prometheus`; `Rocky Linux 9.9` `extra:epel:prometheus`; `Fedora 45 Cloud` `pkg:prometheus`; `Alpine Linux 3.24.4` `pkg:prometheus`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pt-query-digest`: `Ubuntu 24.04 LTS` `pkg:percona-toolkit`; `Debian 12 (bookworm)` `pkg:percona-toolkit`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `pt-show-grants`: `Ubuntu 24.04 LTS` `pkg:percona-toolkit`; `Debian 12 (bookworm)` `pkg:percona-toolkit`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `redis-benchmark`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`
- `redis-server`: `Ubuntu 24.04 LTS` `pkg:redis-server`; `Debian 12 (bookworm)` `pkg:redis-server`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `runuser`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:runuser`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vacuumdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `xtrabackup`: `Ubuntu 24.04 LTS` `pkg:percona-xtrabackup`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`

### `39-learn-senior-architecture.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `ab`: `Ubuntu 24.04 LTS` `pkg:apache2-utils`; `Debian 12 (bookworm)` `pkg:apache2-utils`; `Rocky Linux 9.9` `pkg:httpd-tools`; `Fedora 45 Cloud` `pkg:httpd-tools`; `Alpine Linux 3.24.4` `pkg:apache2-utils`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apk`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `y`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `glab`: `Ubuntu 24.04 LTS` `pkg:glab`; `Debian 12 (bookworm)` `pkg:glab`; `Rocky Linux 9.9` `extra:epel:glab`; `Fedora 45 Cloud` `pkg:glab`; `Alpine Linux 3.24.4` `pkg:glab`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pgbackrest`: `Ubuntu 24.04 LTS` `pkg:pgbackrest`; `Debian 12 (bookworm)` `pkg:pgbackrest`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:pgbackrest`
- `pgbench`: `Ubuntu 24.04 LTS` `pkg:postgresql`; `Debian 12 (bookworm)` `pkg:postgresql`; `Rocky Linux 9.9` `pkg:postgresql-contrib`; `Fedora 45 Cloud` `pkg:postgresql-contrib`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `rabbitmqctl`: `Ubuntu 24.04 LTS` `pkg:rabbitmq-server`; `Debian 12 (bookworm)` `pkg:rabbitmq-server`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:rabbitmq-server`; `Alpine Linux 3.24.4` `pkg:rabbitmq-server`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `40-career-ladder.md`

- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `gitleaks`: `Ubuntu 24.04 LTS` `pkg:gitleaks`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:gitleaks`; `Alpine Linux 3.24.4` `vendor`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`

### `41-problems-linux-systems.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-config`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `blkid`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `exportfs`: `Ubuntu 24.04 LTS` `pkg:nfs-kernel-server`; `Debian 12 (bookworm)` `pkg:nfs-kernel-server`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `fsck.ext4`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`
- `getfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`
- `gpg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:gpg`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gpg`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`
- `grub-install`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:grub`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `hwclock`: `Ubuntu 24.04 LTS` `pkg:util-linux-extra`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `lsinitramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `lvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `mdadm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mdadm`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:mdadm`; `Alpine Linux 3.24.4` `pkg:mdadm`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `needrestart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:needrestart`; `Rocky Linux 9.9` `extra:epel:needrestart`; `Fedora 45 Cloud` `pkg:needrestart`; `Alpine Linux 3.24.4` `-`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `pkexec`: `Ubuntu 24.04 LTS` `pkg:pkexec`; `Debian 12 (bookworm)` `pkg:pkexec`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:polkit`; `Alpine Linux 3.24.4` `pkg:polkit-common`
- `pvresize`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `pvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `reboot`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `restorecon`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `run-parts`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:crontabs`; `Alpine Linux 3.24.4` `bb`
- `sealert`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:setroubleshoot-server`; `Alpine Linux 3.24.4` `-`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`
- `setfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`
- `setsebool`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `sgdisk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:gdisk`; `Alpine Linux 3.24.4` `y`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-delta`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tune2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `tuned-adm`: `Ubuntu 24.04 LTS` `pkg:tuned`; `Debian 12 (bookworm)` `pkg:tuned`; `Rocky Linux 9.9` `pkg:tuned`; `Fedora 45 Cloud` `pkg:tuned`; `Alpine Linux 3.24.4` `pkg:tuned`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `unattended-upgrade`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `update-grub`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:grub`
- `update-initramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `42-problems-network-dns-tls-vpn.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `at`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`
- `atq`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `ifconfig`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`
- `ifreload`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `pkg:ifupdown2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `ip6tables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `iptables-legacy`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:iptables-legacy`; `Fedora 45 Cloud` `pkg:iptables-legacy`; `Alpine Linux 3.24.4` `pkg:iptables-legacy`
- `iptables-nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `keytool`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jre-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jre-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-headless`; `Alpine Linux 3.24.4` `-`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `named-checkconf`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`
- `named-checkzone`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netbird`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:netbird`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `rndc`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tailscale`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:tailscale`; `Alpine Linux 3.24.4` `pkg:tailscale`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `unbound-checkconf`: `Ubuntu 24.04 LTS` `pkg:unbound`; `Debian 12 (bookworm)` `pkg:unbound`; `Rocky Linux 9.9` `pkg:unbound`; `Fedora 45 Cloud` `pkg:unbound`; `Alpine Linux 3.24.4` `pkg:unbound`
- `unbound-control`: `Ubuntu 24.04 LTS` `pkg:unbound`; `Debian 12 (bookworm)` `pkg:unbound`; `Rocky Linux 9.9` `pkg:unbound`; `Fedora 45 Cloud` `pkg:unbound`; `Alpine Linux 3.24.4` `pkg:unbound`
- `update-alternatives`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`
- `wg-quick`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg-quick`

### `43-traefik-and-reverse-proxies.md`

- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `caddy`: `Ubuntu 24.04 LTS` `pkg:caddy`; `Debian 12 (bookworm)` `pkg:caddy`; `Rocky Linux 9.9` `extra:epel:caddy`; `Fedora 45 Cloud` `pkg:caddy`; `Alpine Linux 3.24.4` `pkg:caddy`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `haproxy`: `Ubuntu 24.04 LTS` `pkg:haproxy`; `Debian 12 (bookworm)` `pkg:haproxy`; `Rocky Linux 9.9` `pkg:haproxy`; `Fedora 45 Cloud` `pkg:haproxy`; `Alpine Linux 3.24.4` `pkg:haproxy`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx`; `Fedora 45 Cloud` `pkg:nginx`; `Alpine Linux 3.24.4` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `socat`: `Ubuntu 24.04 LTS` `pkg:socat`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:socat`; `Fedora 45 Cloud` `pkg:socat`; `Alpine Linux 3.24.4` `pkg:socat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `traefik`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:traefik`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`

### `44-problems-docker-swarm-registry.md`

- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `docker-compose`: `Ubuntu 24.04 LTS` `pkg:docker-compose`; `Debian 12 (bookworm)` `pkg:docker-compose`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-compose-switch`; `Alpine Linux 3.24.4` `pkg:docker-cli-compose`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`
- `dockerd-rootless-setuptool.sh`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:moby-engine-rootless-extras`; `Alpine Linux 3.24.4` `-`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `nano`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:nano`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nano`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pct`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `qm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`
- `which`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `pkg:which`; `Alpine Linux 3.24.4` `bb`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `45-dokploy-and-self-hosted-paas.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd`; `Fedora 45 Cloud` `pkg:httpd`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `nixpacks`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pct`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`

### `46-problems-kubernetes.md`

- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `argocd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`
- `containerd`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`
- `ctr`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd-ctr`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `etcdctl`: `Ubuntu 24.04 LTS` `pkg:etcd-client`; `Debian 12 (bookworm)` `pkg:etcd-client`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:etcd-ctl`
- `etcdutl`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `iotop`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `pkg:iotop`; `Fedora 45 Cloud` `pkg:iotop-c`; `Alpine Linux 3.24.4` `pkg:iotop`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `k3s`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:k3s`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `multipath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:multipath-tools`; `Rocky Linux 9.9` `pkg:device-mapper-multipath`; `Fedora 45 Cloud` `pkg:device-mapper-multipath`; `Alpine Linux 3.24.4` `pkg:multipath-tools`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `swapoff`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`

### `47-cicd-gitlab-jenkins-actions-argocd.md`

- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `argocd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `buildah`: `Ubuntu 24.04 LTS` `pkg:buildah`; `Debian 12 (bookworm)` `pkg:buildah`; `Rocky Linux 9.9` `pkg:buildah`; `Fedora 45 Cloud` `pkg:buildah`; `Alpine Linux 3.24.4` `pkg:buildah`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `flux`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:flux`
- `gh`: `Ubuntu 24.04 LTS` `pkg:gh`; `Debian 12 (bookworm)` `pkg:gh`; `Rocky Linux 9.9` `extra:epel:gh`; `Fedora 45 Cloud` `pkg:gh`; `Alpine Linux 3.24.4` `pkg:github-cli`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `gitlab-runner`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:gitlab-runner`
- `java`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jre-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jre-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-headless`; `Alpine Linux 3.24.4` `pkg:openjdk21-jre-headless`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `npm`: `Ubuntu 24.04 LTS` `pkg:npm`; `Debian 12 (bookworm)` `pkg:npm`; `Rocky Linux 9.9` `pkg:npm`; `Fedora 45 Cloud` `pkg:nodejs-npm`; `Alpine Linux 3.24.4` `pkg:npm`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `update-alternatives`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`

### `48-wazuh-and-security-tools.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `fail2ban-regex`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`
- `filebeat`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `gpg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:gpg`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gpg`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `postconf`: `Ubuntu 24.04 LTS` `pkg:postfix`; `Debian 12 (bookworm)` `pkg:postfix`; `Rocky Linux 9.9` `pkg:postfix`; `Fedora 45 Cloud` `pkg:postfix`; `Alpine Linux 3.24.4` `pkg:postfix`
- `postmap`: `Ubuntu 24.04 LTS` `pkg:postfix`; `Debian 12 (bookworm)` `pkg:postfix`; `Rocky Linux 9.9` `pkg:postfix`; `Fedora 45 Cloud` `pkg:postfix`; `Alpine Linux 3.24.4` `pkg:postfix`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `vault`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`

### `49-observability-stack-problems.md`

- `alloy`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:alloy`
- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `grafana`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `pkg:grafana`; `Fedora 45 Cloud` `pkg:grafana`; `Alpine Linux 3.24.4` `pkg:grafana`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `logcli`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:loki-logcli`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `pwgen`: `Ubuntu 24.04 LTS` `pkg:pwgen`; `Debian 12 (bookworm)` `pkg:pwgen`; `Rocky Linux 9.9` `extra:epel:pwgen`; `Fedora 45 Cloud` `pkg:pwgen`; `Alpine Linux 3.24.4` `pkg:pwgen`
- `setcap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-setcap`
- `sqlite3`: `Ubuntu 24.04 LTS` `pkg:sqlite3`; `Debian 12 (bookworm)` `pkg:sqlite3`; `Rocky Linux 9.9` `pkg:sqlite`; `Fedora 45 Cloud` `pkg:sqlite`; `Alpine Linux 3.24.4` `pkg:sqlite`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`
- `zabbix_get`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `pkg:zabbix-proxy-mysql`; `Rocky Linux 9.9` `extra:epel:zabbix`; `Fedora 45 Cloud` `pkg:zabbix`; `Alpine Linux 3.24.4` `pkg:zabbix-utils`

### `50-problems-cloud-iac-proxmox.md`

- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-config`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-inventory`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-lint`: `Ubuntu 24.04 LTS` `pkg:ansible-lint`; `Debian 12 (bookworm)` `pkg:ansible-lint`; `Rocky Linux 9.9` `extra:epel:python3-ansible-lint`; `Fedora 45 Cloud` `pkg:python3-ansible-lint`; `Alpine Linux 3.24.4` `pkg:ansible-lint`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-vault`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `bridge`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`
- `ceph`: `Ubuntu 24.04 LTS` `pkg:ceph-common`; `Debian 12 (bookworm)` `pkg:ceph-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:ceph-common`; `Alpine Linux 3.24.4` `pkg:ceph18-common`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`
- `corosync-cfgtool`: `Ubuntu 24.04 LTS` `pkg:corosync`; `Debian 12 (bookworm)` `pkg:corosync`; `Rocky Linux 9.9` `extra:epel:corosync`; `Fedora 45 Cloud` `pkg:corosync`; `Alpine Linux 3.24.4` `-`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`
- `ifreload`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `pkg:ifupdown2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `packer`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `clash:vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `pct`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `poweroff`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `proxmox-backup-manager`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `pvecm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `pvesubscription`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `pveum`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `pveversion`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `qm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `resize2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-initramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `whois`: `Ubuntu 24.04 LTS` `pkg:whois`; `Debian 12 (bookworm)` `pkg:whois`; `Rocky Linux 9.9` `pkg:whois`; `Fedora 45 Cloud` `pkg:whois`; `Alpine Linux 3.24.4` `bb`
- `zfs`: `Ubuntu 24.04 LTS` `pkg:zfsutils-linux`; `Debian 12 (bookworm)` `extra:contrib:zfsutils-linux`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:zfs`

### `51-problems-databases-storage-backup.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `borg`: `Ubuntu 24.04 LTS` `pkg:borgbackup`; `Debian 12 (bookworm)` `pkg:borgbackup`; `Rocky Linux 9.9` `extra:epel:borgbackup`; `Fedora 45 Cloud` `pkg:borgbackup`; `Alpine Linux 3.24.4` `pkg:borgbackup`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`
- `flyway`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `liquibase`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `mc`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `mongosh`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `mysqldump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_dumpall`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_isready`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pgbackrest`: `Ubuntu 24.04 LTS` `pkg:pgbackrest`; `Debian 12 (bookworm)` `pkg:pgbackrest`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:pgbackrest`
- `proxmox-backup-manager`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `qm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `rclone`: `Ubuntu 24.04 LTS` `pkg:rclone`; `Debian 12 (bookworm)` `pkg:rclone`; `Rocky Linux 9.9` `extra:epel:rclone`; `Fedora 45 Cloud` `pkg:rclone`; `Alpine Linux 3.24.4` `pkg:rclone`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `vacuumdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `velero`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `zfs`: `Ubuntu 24.04 LTS` `pkg:zfsutils-linux`; `Debian 12 (bookworm)` `extra:contrib:zfsutils-linux`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:zfs`

### `52-devops-day-to-day.md`

- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`
- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`
- `gitlab-runner`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:gitlab-runner`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `k6`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`
- `mc`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`

### `53-oss-devops-toolbox.md`

- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`
- `argocd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `bao`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:openbao`; `Fedora 45 Cloud` `pkg:openbao`; `Alpine Linux 3.24.4` `pkg:openbao`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`
- `k3s`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:k3s`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`

### `54-practice-arena.md`

- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`

## Not on every system, used by no module

- `a2disconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `age`: `Ubuntu 24.04 LTS` `pkg:age`; `Debian 12 (bookworm)` `pkg:age`; `Rocky Linux 9.9` `extra:epel:age`; `Fedora 45 Cloud` `pkg:age`; `Alpine Linux 3.24.4` `pkg:age`
- `apropos`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:man-db`
- `cilium`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `dumpe2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `e2fsck`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`
- `grub-mkconfig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:grub`
- `grub2-mkconfig`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`
- `gunicorn`: `Ubuntu 24.04 LTS` `pkg:gunicorn`; `Debian 12 (bookworm)` `pkg:gunicorn`; `Rocky Linux 9.9` `extra:epel:python3-gunicorn`; `Fedora 45 Cloud` `pkg:python3-gunicorn`; `Alpine Linux 3.24.4` `pkg:py3-gunicorn`
- `mcelog`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `pkg:mcelog`; `Fedora 45 Cloud` `pkg:mcelog`; `Alpine Linux 3.24.4` `-`
- `mkfs.xfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs`
- `ncat`: `Ubuntu 24.04 LTS` `pkg:ncat`; `Debian 12 (bookworm)` `pkg:ncat`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `pkg:nmap-ncat`; `Alpine Linux 3.24.4` `pkg:nmap-ncat`
- `nerdctl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:nerdctl`
- `pip3`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`
- `pvesm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`
- `readarray`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`
- `screen`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:screen`; `Fedora 45 Cloud` `pkg:screen`; `Alpine Linux 3.24.4` `pkg:screen`
- `tofu`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:opentofu`; `Fedora 45 Cloud` `pkg:opentofu`; `Alpine Linux 3.24.4` `pkg:opentofu`
- `unattended-upgrades`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`
- `yamllint`: `Ubuntu 24.04 LTS` `pkg:yamllint`; `Debian 12 (bookworm)` `pkg:yamllint`; `Rocky Linux 9.9` `extra:epel:yamllint`; `Fedora 45 Cloud` `pkg:yamllint`; `Alpine Linux 3.24.4` `pkg:yamllint`
- `yum`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`
- `zpool`: `Ubuntu 24.04 LTS` `pkg:zfsutils-linux`; `Debian 12 (bookworm)` `extra:contrib:zfsutils-linux`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:zfs`

## Overrides applied

| Name | System | Status | Reason |
| --- | --- | --- | --- |
| apt | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-cache | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-cache | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-cache | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-config | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-config | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-config | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-get | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-get | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-get | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-key | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-key | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-key | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-mark | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-mark | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-mark | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg-query | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg-query | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg-query | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dnf | ubuntu-24.04 | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| dnf | debian-12 | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| dnf | alpine | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| yum | ubuntu-24.04 | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| yum | debian-12 | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| yum | alpine | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| rpm | ubuntu-24.04 | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| rpm | debian-12 | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| rpm | alpine | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| apk | ubuntu-24.04 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | debian-12 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | rocky-9 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | fedora | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| httpd | ubuntu-24.04 | other | only merecat, another web server, ships /usr/sbin/httpd here; httpd is the RHEL-family name for Apache |
| httpd | debian-12 | other | only merecat, another web server, ships /usr/sbin/httpd here; httpd is the RHEL-family name for Apache |
| needs-restarting | ubuntu-24.04 | other | only zypper (openSUSE's package manager) ships it here; needs-restarting is a RHEL-family dnf tool |
| needs-restarting | debian-12 | other | only zypper (openSUSE's package manager) ships it here; needs-restarting is a RHEL-family dnf tool |
| update-alternatives | alpine | other | only dpkg (Debian's package manager) ships it here; Alpine has no alternatives system |
| docker | rocky-9 | vendor | only podman-docker (a podman shim) ships /usr/bin/docker; Docker CE comes from Docker's repository |
| docker-compose | rocky-9 | vendor | not in Rocky's repositories; Docker CE comes from Docker's own repository |
| dockerd | rocky-9 | vendor | not in Rocky's repositories; Docker CE comes from Docker's own repository |
| vault | rocky-9 | vendor | only openbao-vault-compat (OpenBao's vault shim) ships vault; Vault comes from HashiCorp |
| vault | fedora | vendor | only openbao-vault-compat (OpenBao's vault shim) ships vault; Vault comes from HashiCorp |
| tofu | ubuntu-24.04 | vendor | python3-ufo-tofu ships an unrelated /usr/bin/tofu; OpenTofu comes from its own repository |
| kubectl | debian-12 | vendor | kubernetes-client is kubectl 1.20 (2021); a current kubectl comes from pkgs.k8s.io |
| kubectl | fedora | vendor | one package per Kubernetes minor (kubernetes1.33-client to 1.37); match the cluster: pkgs.k8s.io |
| kubeadm | fedora | vendor | one package per Kubernetes minor (kubernetes1.33-kubeadm to 1.37); match the cluster: pkgs.k8s.io |
| packer | debian-12 | vendor | Debian's packer is 1.6.6 (2020); a current Packer comes from HashiCorp's repository |
| java | alpine | pkg:openjdk21-jre-headless | java-common only manages the java link (depends on /bin/sh alone); openjdk21-jre-headless brings a JRE |
| createdb | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| createdb | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| dropdb | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| dropdb | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_basebackup | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_basebackup | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_dump | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_dump | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_dumpall | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_dumpall | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_isready | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_isready | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_restore | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_restore | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pgbench | debian-12 | pkg:postgresql | postgresql-client-common only links it to pg_wrapper; the program is in postgresql-15 (via postgresql) |
| pgbench | ubuntu-24.04 | pkg:postgresql | postgresql-client-common only links it to pg_wrapper; the program is in postgresql-16 (via postgresql) |
| psql | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| psql | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| vacuumdb | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| vacuumdb | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| mc | ubuntu-24.04 | vendor | the mc package is Midnight Commander; the handbook's mc is the MinIO client, from MinIO's own downloads |
| mc | debian-12 | vendor | the mc package is Midnight Commander; the handbook's mc is the MinIO client, from MinIO's own downloads |
| mc | rocky-9 | vendor | the mc package is Midnight Commander; the handbook's mc is the MinIO client, from MinIO's own downloads |
| mc | fedora | vendor | the mc package is Midnight Commander; the handbook's mc is the MinIO client, from MinIO's own downloads |
| mc | alpine | vendor | the mc package is Midnight Commander; the handbook's mc is the MinIO client, from MinIO's own downloads |
| apache2 | ubuntu-24.04 | pkg:apache2 | apache2-bin ships only the binary; apache2 brings apache2.service, /etc/apache2 and a2enmod |
| apache2 | debian-12 | pkg:apache2 | apache2-bin ships only the binary; apache2 brings apache2.service, /etc/apache2 and a2enmod |
| nginx | rocky-9 | pkg:nginx | nginx-core ships the binary and nginx.conf; nginx brings nginx.service and requires nginx-core |
| nginx | fedora | pkg:nginx | nginx-core ships the binary and nginx.conf; nginx brings nginx.service and requires nginx-core |
| httpd | rocky-9 | pkg:httpd | httpd-core ships the binaries and httpd.conf; httpd brings httpd.service and requires httpd-core |
| httpd | fedora | pkg:httpd | httpd-core ships the binaries and httpd.conf; httpd brings httpd.service and requires httpd-core |
| apachectl | rocky-9 | pkg:httpd | httpd-core ships the binaries and httpd.conf; httpd brings httpd.service and requires httpd-core |
| apachectl | fedora | pkg:httpd | httpd-core ships the binaries and httpd.conf; httpd brings httpd.service and requires httpd-core |
| zfs | ubuntu-24.04 | pkg:zfsutils-linux | zfs-fuse (universe) is ZFS on FUSE 0.7.0; zfsutils-linux (main) ships the OpenZFS 2.2 zfs and zpool |
| zpool | ubuntu-24.04 | pkg:zfsutils-linux | zfs-fuse (universe) is ZFS on FUSE 0.7.0; zfsutils-linux (main) ships the OpenZFS 2.2 zfs and zpool |
| zfs | debian-12 | extra:contrib:zfsutils-linux | zfs-fuse (main) is ZFS on FUSE 0.7.0; zfsutils-linux in contrib ships the OpenZFS 2.1 zfs and zpool |
| zpool | debian-12 | extra:contrib:zfsutils-linux | zfs-fuse (main) is ZFS on FUSE 0.7.0; zfsutils-linux in contrib ships the OpenZFS 2.1 zfs and zpool |
| packer | rocky-9 | clash:vendor | /usr/sbin/packer is cracklib's dictionary tool (cracklib-dicts); HashiCorp Packer comes from HashiCorp's repo |
| smem | alpine | - | only cfitsio, an unrelated FITS data library, ships a program named smem here; smem itself is not packaged |
| iotop | debian-12 | pkg:iotop-c | ships /usr/sbin/iotop-c; its postinst links /usr/sbin/iotop with update-alternatives |
| iotop | ubuntu-24.04 | pkg:iotop-c | ships /usr/sbin/iotop-c; its postinst links /usr/sbin/iotop with update-alternatives |
| java | debian-12 | pkg:openjdk-17-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/java with update-alternatives |
| java | ubuntu-24.04 | pkg:openjdk-21-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/java with update-alternatives |
| jcmd | debian-12 | pkg:openjdk-17-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jcmd with update-alternatives |
| jcmd | ubuntu-24.04 | pkg:openjdk-21-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jcmd with update-alternatives |
| jstack | debian-12 | pkg:openjdk-17-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstack with update-alternatives |
| jstack | ubuntu-24.04 | pkg:openjdk-21-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstack with update-alternatives |
| jstat | debian-12 | pkg:openjdk-17-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstat with update-alternatives |
| jstat | ubuntu-24.04 | pkg:openjdk-21-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstat with update-alternatives |
| keytool | debian-12 | pkg:openjdk-17-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/keytool with update-alternatives |
| keytool | ubuntu-24.04 | pkg:openjdk-21-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/keytool with update-alternatives |
| nc | debian-12 | pkg:netcat-openbsd | ships /bin/nc.openbsd; its postinst links /bin/nc with update-alternatives |
| php | debian-12 | pkg:php8.2-cli | ships /usr/bin/php8.2; its postinst links /usr/bin/php with update-alternatives |
| php | ubuntu-24.04 | pkg:php8.3-cli | ships /usr/bin/php8.3; its postinst links /usr/bin/php with update-alternatives |
| sar | debian-12 | pkg:sysstat | ships /usr/bin/sar.sysstat; its postinst links /usr/bin/sar with update-alternatives |
| telnet | debian-12 | pkg:inetutils-telnet | ships /usr/bin/inetutils-telnet; its postinst links /usr/bin/telnet with update-alternatives |
| traceroute | ubuntu-24.04 | pkg:traceroute | ships /usr/bin/traceroute.db; its postinst links /usr/bin/traceroute with update-alternatives |
| argocd | ubuntu-24.04 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | debian-12 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | rocky-9 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | fedora | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | alpine | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| aws | ubuntu-24.04 | vendor | not packaged here; AWS CLI v2 comes from AWS's own installer |
| bao | ubuntu-24.04 | vendor | not packaged here; OpenBao comes from the project's own packages |
| bao | debian-12 | vendor | not packaged here; OpenBao comes from the project's own packages |
| canonical-livepatch | ubuntu-24.04 | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/canonical-livepatch) |
| canonical-livepatch | debian-12 | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/canonical-livepatch) |
| canonical-livepatch | rocky-9 | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/canonical-livepatch) |
| canonical-livepatch | fedora | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/canonical-livepatch) |
| canonical-livepatch | alpine | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/canonical-livepatch) |
| cilium | ubuntu-24.04 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | debian-12 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | rocky-9 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | fedora | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | alpine | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cosign | ubuntu-24.04 | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| cosign | debian-12 | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| cosign | rocky-9 | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| cosign | fedora | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| crictl | ubuntu-24.04 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| crictl | debian-12 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| crictl | rocky-9 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| cscli | rocky-9 | vendor | not packaged here; CrowdSec (cscli) comes from CrowdSec's own repository |
| cscli | fedora | vendor | not packaged here; CrowdSec (cscli) comes from CrowdSec's own repository |
| cscli | alpine | vendor | not packaged here; CrowdSec (cscli) comes from CrowdSec's own repository |
| filebeat | ubuntu-24.04 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | debian-12 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | rocky-9 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | fedora | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | alpine | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| flux | ubuntu-24.04 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | debian-12 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | rocky-9 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | fedora | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flyway | ubuntu-24.04 | vendor | in no system's repositories; Flyway comes from Redgate's own downloads |
| flyway | debian-12 | vendor | in no system's repositories; Flyway comes from Redgate's own downloads |
| flyway | rocky-9 | vendor | in no system's repositories; Flyway comes from Redgate's own downloads |
| flyway | fedora | vendor | in no system's repositories; Flyway comes from Redgate's own downloads |
| flyway | alpine | vendor | in no system's repositories; Flyway comes from Redgate's own downloads |
| gitlab-runner | ubuntu-24.04 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | debian-12 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | rocky-9 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | fedora | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitleaks | debian-12 | vendor | not packaged here; gitleaks comes from the project's GitHub releases |
| gitleaks | rocky-9 | vendor | not packaged here; gitleaks comes from the project's GitHub releases |
| gitleaks | alpine | vendor | not packaged here; gitleaks comes from the project's GitHub releases |
| helm | ubuntu-24.04 | vendor | not packaged here; Helm comes from the Helm project's installer or repository |
| helm | debian-12 | vendor | not packaged here; Helm comes from the Helm project's installer or repository |
| k3s | ubuntu-24.04 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | debian-12 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | rocky-9 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | fedora | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k6 | ubuntu-24.04 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | debian-12 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | rocky-9 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | fedora | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | alpine | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| kubeadm | ubuntu-24.04 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubeadm | debian-12 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubeadm | rocky-9 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubectl | ubuntu-24.04 | vendor | not packaged here; kubectl comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubectl | rocky-9 | vendor | not packaged here; kubectl comes from the Kubernetes project's repository (pkgs.k8s.io) |
| liquibase | ubuntu-24.04 | vendor | in no system's repositories; Liquibase comes from the project's own repository or releases |
| liquibase | debian-12 | vendor | in no system's repositories; Liquibase comes from the project's own repository or releases |
| liquibase | rocky-9 | vendor | in no system's repositories; Liquibase comes from the project's own repository or releases |
| liquibase | fedora | vendor | in no system's repositories; Liquibase comes from the project's own repository or releases |
| liquibase | alpine | vendor | in no system's repositories; Liquibase comes from the project's own repository or releases |
| logcli | ubuntu-24.04 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | debian-12 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | rocky-9 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | fedora | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| mongosh | ubuntu-24.04 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | debian-12 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | rocky-9 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | fedora | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | alpine | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| multipass | ubuntu-24.04 | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/multipass) |
| multipass | debian-12 | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/multipass) |
| multipass | rocky-9 | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/multipass) |
| multipass | fedora | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/multipass) |
| multipass | alpine | vendor | in no system's repositories; a snap from Canonical (snapcraft.io/multipass) |
| nerdctl | ubuntu-24.04 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | debian-12 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | rocky-9 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | fedora | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| netbird | ubuntu-24.04 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | debian-12 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | rocky-9 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | fedora | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| packer | ubuntu-24.04 | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| packer | fedora | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| packer | alpine | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| pct | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| proxmox-backup-manager | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | debian-12 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | rocky-9 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | fedora | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | alpine | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| pvecm | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesubscription | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesubscription | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesubscription | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesubscription | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesubscription | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveum | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveum | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveum | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveum | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveum | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| py-spy | ubuntu-24.04 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | debian-12 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | rocky-9 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | fedora | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | alpine | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| qm | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| sops | ubuntu-24.04 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | debian-12 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | rocky-9 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | fedora | vendor | not packaged here; sops comes from the project's GitHub releases |
| sqlcmd | ubuntu-24.04 | vendor | in no system's repositories; sqlcmd comes from Microsoft's own package repository |
| sqlcmd | debian-12 | vendor | in no system's repositories; sqlcmd comes from Microsoft's own package repository |
| sqlcmd | rocky-9 | vendor | in no system's repositories; sqlcmd comes from Microsoft's own package repository |
| sqlcmd | fedora | vendor | in no system's repositories; sqlcmd comes from Microsoft's own package repository |
| sqlcmd | alpine | vendor | in no system's repositories; sqlcmd comes from Microsoft's own package repository |
| syft | ubuntu-24.04 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | debian-12 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | rocky-9 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | fedora | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| tailscale | ubuntu-24.04 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| tailscale | debian-12 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| tailscale | rocky-9 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| terraform | ubuntu-24.04 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | debian-12 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | rocky-9 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | fedora | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | alpine | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| tofu | debian-12 | vendor | not packaged here; OpenTofu comes from its own repository or installer |
| traefik | ubuntu-24.04 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | debian-12 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | rocky-9 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | fedora | vendor | not packaged here; Traefik comes from the project's releases or container image |
| trivy | ubuntu-24.04 | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| trivy | debian-12 | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| trivy | alpine | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| vault | ubuntu-24.04 | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| vault | debian-12 | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| vault | alpine | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| velero | ubuntu-24.04 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | debian-12 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | rocky-9 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | fedora | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | alpine | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |

## Skipped words

- `/usr/share/gitlab-runner/clear-docker-cache`: not a plain name
- `/var/ossec/bin/agent_control`: not a plain name
- `/var/ossec/bin/wazuh-logtest`: not a plain name

## Excluded cards

- `Enter-PSSession / Invoke-Command`
- `Get-CimInstance`
- `Get-Counter`
- `Get-HotFix / wusa / Get-WindowsUpdateLog`
- `Get-IISSite / Get-WebBinding`
- `Get-NetAdapter / netsh wlan`
- `Get-NetTCPConnection`
- `Get-Process`
- `Get-Service / sc.exe`
- `Get-Volume / Get-ChildItem`
- `Get-WinEvent`
- `New-NetFirewallRule / Get-NetFirewallRule`
- `Resolve-DnsName / Clear-DnsClientCache`
- `Select-Object / Where-Object / Sort-Object`
- `Start-Job / Get-Job`
- `Test-NetConnection`
- `bcdedit / msconfig`
- `brew / softwareupdate / pkgutil / xcode-select`
- `chkdsk`
- `curl.exe`
- `diskutil`
- `findstr / Get-Content`
- `fs_usage / mdutil`
- `ipconfig`
- `launchctl`
- `log show / log stream`
- `logman`
- `mstsc / qwinsta / rwinsta`
- `net`
- `netsh http`
- `netsh int`
- `nettop`
- `networkQuality / wdutil`
- `networksetup / ipconfig getifaddr`
- `nltest / w32tm`
- `open`
- `pathping / tracert`
- `pmset`
- `sample / spindump`
- `schtasks / Get-ScheduledTask`
- `scutil --dns / dscacheutil`
- `spctl / xattr`
- `sw_vers / system_profiler`
- `tasklist / taskkill`
- `tmutil`
- `vm_stat / memory_pressure`
- `vmware-toolbox-cmd`

## This run

- Probed: `ubuntu-24.04`, `debian-12`, `rocky-9`, `fedora`, `alpine`
- Kept from an earlier run: none
- Run time: 3 min 30 s
