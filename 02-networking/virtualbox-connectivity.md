# VirtualBox: Inter-VM connectivity troubleshooting

## Context
Personal lab, November 2026. Two virtual machines, including a Windows guest, were used to establish a working virtual network.

## Objective
Verify communication between virtual machines before proceeding with security exercises.

## Troubleshooting record
1. Started both virtual machines and attempted connectivity testing.
2. Initial ping attempts transmitted packets but received no replies.
3. Reviewed virtual network configuration and guest connectivity during iterative troubleshooting.
4. Repeated the connectivity test and confirmed a successful ping with no packet loss.

## Result
The final reported test succeeded with zero packet loss. This established connectivity for the tested path at that time.

## Lessons learned
A running VM does not guarantee network reachability. Check virtual adapters, addressing and guest firewall behavior systematically, and retest after changes. These are general troubleshooting considerations, not a claim that any one of them was the confirmed root cause.

## Evidence status
Reconstructed from the original troubleshooting conversation and reported test outcome. Exact addresses, adapter mode, command output and the decisive configuration change have not been recovered. The broader security lab remains in development.
