# Servers and peer-to-peer nodes: SRV-01 to SRV-06, P2P-01 to P2P-04

First ask whether the project needs a server at all (see `aossie-architecture`). If it does, anyone
must be able to run their own.

## Releases (SRV-01 to SRV-03, P2P-01 to P2P-03; mature only)

A workflow on version tags that tests, builds binaries or a container image for x86-64 and ARM64,
and attaches them with checksums to a GitHub release. Mark betas as pre-releases.

## README sections for servers

Test each command. State ports, environment variables, where data is stored, how to back it up and
how to upgrade.

- **At home (SRV-04):**
  1. Run the server, as a service that restarts after a reboot.
  2. Give the machine a fixed local address and forward ports 80 and 443 on the router.
  3. DNS, *static IP*: an `A` record (and `AAAA` for IPv6) that points to the public address.
  4. DNS, *dynamic IP*: a dynamic DNS client that updates the record when the address changes, with a
     low TTL.
  5. If the provider uses CGNAT (the router's WAN address differs from the public one), port
     forwarding cannot work: use IPv6, ask for a public address, or use a tunnel or relay.
  6. HTTPS through a reverse proxy with automatic certificates, such as Caddy.
  7. Security: open only those ports, keep the system updated, do not expose the admin interface.
- **Managed services (SRV-05):** steps for at least one that fits. Services such as Vercel run
  short-lived functions: no permanent processes and no lasting local disk. If the server needs
  those, say so and describe a service that supports them.
- **VPS (SRV-06):** create the server, add an SSH key and a non-root user, set up the firewall,
  install (container or service), DNS, HTTPS, updates and backups. Keep it independent of the
  provider.

## Peer-to-peer nodes

- **P2P-04:** three nodes, on three machines, in three different local networks. Three containers on
  one computer do not count, because NAT traversal is what usually fails. Cover discovery, exchange
  in all directions, one node leaving and returning, and two nodes behind NAT.
- Record versions, network types, commands and logs in the repo, without publishing the
  participants' IP addresses. Three contributors can do this together.
- Automate a multi-node test on one machine for CI as well; it complements the real one.
