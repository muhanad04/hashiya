# Making software faster

Servers, scripts and algorithms. For pages, read [browser speed](../interface/rendering.md).

### Measure before changing anything

Write down the workload, the machine, the number that matters and its value now. Profile the real path. The slow part is rarely where it looks.

> **Must.**
> **Check:** the pull request has before and after, from the same workload.

### Look at the slow end

An average hides the people who suffer. Use the 95th and 99th percentile. A page that makes 20 calls meets the slowest one per cent about one time in five.

> **Should.** 1 − 0.99²⁰ ≈ 18%.

### Fix in this order

1. Do not do it: remove the call, the column, the feature.
2. Do it once: move it out of the loop, batch the queries.
3. Use the right structure: a map instead of searching a list, an index instead of a scan.
4. Do it later, or beforehand.
5. Remember it: a cache.
6. Do it in parallel.
7. Write it in something faster.

> **Should.** Later steps cost more to keep.

### Know when growth matters

Twenty items: anything works. A loop inside a loop over 10,000 items is 100 million steps. `includes` or `find` inside a `map` is the usual culprit. Limit the size of whatever users can control.

> **Must** where input is not limited.
> **Check:** time it at 1x, 10x and 100x of today's data.

### Caching needs three answers

What is the key, including user, language and permissions? When does it become wrong? What happens when it is empty and a thousand requests arrive? If you cannot answer, do not cache.

> **Must.** Give every cache a maximum size.

### Memoise when it is slow and repeats

Comparing inputs and holding old results costs too. React's compiler does this for you where it is enabled.

> **Should.**

### Parallel work has a ceiling

If a tenth of the job must run alone, it can never be more than ten times faster (Amdahl's law). Copying data between workers often costs more than the work.

> **Tune.**

### Debounce, throttle, batch

Debounce when only the last matters, as in search. Throttle when steady updates matter, as in scroll and progress. Batch when many small writes go to one place. Say what happens to the last one when the page closes.

> **Should.**

### In hot loops, respect the machine

Reuse buffers, keep data in flat typed arrays, avoid creating objects per item, and read memory in order. Only after a profile shows it, since the code gets harder to read.

> **Tune.**

### When a whole machine is slow

For each resource, processor, memory, disk, network and pools, check how busy it is, how much is waiting, and errors.

> **Should.** [The USE method](https://www.brendangregg.com/usemethod.html)

### Benchmark honestly

Warm up, repeat, report the spread, use the result so that it is not optimised away, and compare on the same machine. Use `hyperfine` for commands and the language's own tool for functions. A fast small benchmark does not prove a faster product.

> **Must.**
