# Instructions for L0017

Newest last. Chris writes this file.

## 2026-11-29 20:21:54, Chris, from the dashboard

Looking at the amplitudes as a plot it seems pretty clear that there is no hysteresis.  More seeds won't matter.  Instead run at some lower frequencies.  And determine the pattern that forms.  In experiments, hysteretic onset is related to squares.  Assuming that we don't find any hysteresis at the lower frequencies and assuming that the patterns are square like (they many not make full squares due to the small box and 0 friction), then open a new line.  The hypothesis is that hysteresis depends on friction.  One difficulty is that this seems at odds with the results of Moon (2004).

## 2026-11-29 22:30:55, Chris, from the dashboard

You asked:

> Moon et al. (2004) found only stripes without friction, but this engine makes clear squares at f* 0.27 without friction. Do you want this difference examined (for example their layer depth and frequencies, or a check with the C code) before the friction line is built on it?

Answer:

Start a new line checking Moon results - I'm not sure I believe them.  I think that there might be some insufficiently slow loops and things like that.

## 2026-11-29 22:31:54, Chris, from the dashboard

You asked:

> The friction line needs an engine with friction that survives near onset at low frequency. The unmodified engine with friction stalls in long contacts. When the line opens, should its loops use the nudge, or wait for one of the newer contact methods?

Answer:

start with nudge, but we might replace it later

## 2026-11-29 22:36:11, Chris, from the dashboard

do not stop for cpu limits - keep going I want results not "I stopped even though the cluster was empty and you're not ready for the results"
