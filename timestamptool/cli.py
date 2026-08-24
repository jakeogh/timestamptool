#!/usr/bin/env python3

import click
from asserttool import ic
from clicktool import click_add_options
from clicktool import click_global_options
from clicktool import tvic

from timestamptool import get_timestamp


@click.command()
@click_add_options(click_global_options)
@click.pass_context
def cli(
    ctx: click.Context,
    verbose_inf: bool,
    dict_output: bool,
    verbose: bool = False,
) -> None:
    tty, verbose = tvic(
        ctx=ctx,
        verbose=verbose,
        verbose_inf=verbose_inf,
        ic=ic,
    )

    # printed, not packed: nothing in this stack reads a wire format off this
    # command, and --dict still names the value for a caller that asked for a
    # mapping rather than a bare string
    timestamp = get_timestamp()
    print({None: timestamp} if dict_output else timestamp, flush=True)
