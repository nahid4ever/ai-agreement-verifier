# AI Agreement Verifier

A GenLayer Intelligent Contract that uses consensus-based verification to evaluate whether a claim is consistent with an agreed set of terms.

## Problem

AI agents can increasingly negotiate agreements and perform transactions, but automated agreements need a reliable way to verify claims about whether their terms were satisfied.

A single AI-generated result should not automatically be trusted.

## Solution

AI Agreement Verifier uses GenLayer's Intelligent Contract architecture and Equivalence Principle to evaluate agreement claims.

The contract:

1. Receives agreement terms and a claim.
2. Executes the verification logic through a non-deterministic block.
3. Allows validators to independently verify the proposed result.
4. Uses explicit equivalence criteria to determine whether validator results are acceptable.
5. Stores the consensus-approved verification result.

## Why GenLayer?

Traditional smart contracts require deterministic computation.

Agreement verification can involve natural-language interpretation and other non-deterministic operations. GenLayer provides an Equivalence Principle that allows validators to independently verify non-deterministic results and reach consensus.

## Example

Agreement:

> Seller must deliver 100 units for $500.

Claim:

> Seller delivered 100 units and received $500.

The contract evaluates whether the claim satisfies the agreement and produces a structured verification result.

## Security Design

The validator must not simply check whether the leader's output has valid formatting.

Instead, validators independently evaluate the underlying information and compare the relevant decision fields according to explicit equivalence criteria.

This prevents a correctly formatted but incorrect leader result from automatically becoming the accepted result.

## Research Goals

This project explores:

- How consensus can be applied to agreement verification.
- How equivalence criteria affect validator agreement.
- How independent verification improves security.
- How non-deterministic agreement evaluation can be structured for reusable applications.

## Status

Experimental research and educational implementation.

## References

- GenLayer Intelligent Contracts
- GenLayer Equivalence Principle
