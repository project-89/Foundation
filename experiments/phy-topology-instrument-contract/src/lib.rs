//! Execution-forbidden topology-instrument candidate.
//!
//! This crate is a library only: it deliberately provides no binary target,
//! CLI, filesystem reader, scientific token emitter, or simulation entrypoint.

#![forbid(unsafe_code)]

pub mod current_meter;
pub mod successor;
