# VirtualBox: Inter-VM connectivity troubleshooting

## Context
In November 2026, I started building a personal virtual lab with two VMs, including a Windows guest.

## Objective
Before moving on to security exercises, I needed to get the two machines communicating.

## Troubleshooting record
1. I started both virtual machines and attempted connectivity testing.
2. My initial ping attempts transmitted packets but received no replies.
3. I reviewed virtual network configuration and guest connectivity during iterative troubleshooting.
4. I repeated the connectivity test and confirmed a successful ping with no packet loss.

## Result
My final reported ping succeeded with zero packet loss. This established connectivity for the tested path at that time.

## Lessons learned
A running VM does not guarantee network reachability. Check virtual adapters, addressing and guest firewall behavior systematically, and retest after changes. These are general troubleshooting considerations, not a claim that any one of them was the confirmed root cause.

## Evidence status
I based this write-up on my original troubleshooting conversation and reported test outcome. Exact addresses, adapter mode, command output and the decisive configuration change have not been recovered. The broader security lab remains in development.
