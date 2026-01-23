# Report Generation Performance Analysis

## Summary

I've added comprehensive timing instrumentation to help identify performance bottlenecks in the report generation process. The system now logs timing information for all major operations.

## Potential Performance Bottlenecks Identified

### 1. **Sequential URL Processing** (Major Bottleneck)
- **Location**: `agent.py`, `write_section()` function (lines ~916-940)
- **Issue**: URLs are processed one by one in a sequential loop
- **Impact**: Each URL requires:
  - Network I/O for PDF/HTML extraction (can take 2-10+ seconds per URL)
  - Text chunking and embedding generation
  - FAISS index building
  - Similarity search
  - Or if extraction fails, an additional LLM API call
- **Recommendation**: Consider parallelizing URL processing using `asyncio.gather()` or `concurrent.futures`

### 2. **Multiple LLM API Calls Per Section**
- **Location**: `agent.py`, `write_section()` function
- **Issue**: Each section requires:
  - Section writing LLM call (~5-30 seconds)
  - Section grading/reflection LLM call (~5-30 seconds)
  - Context fetching LLM call if URL processing fails (~5-15 seconds)
- **Impact**: With multiple sections and iterations, this can add significant time
- **Recommendation**: Consider caching or optimizing prompts to reduce token usage

### 3. **Web Search Operations**
- **Location**: `agent.py`, `search_web()` function
- **Issue**: Tavily API calls are made sequentially for each query batch
- **Impact**: Each search can take 2-5 seconds
- **Note**: Already using `asyncio.gather()` for concurrent searches within a batch, which is good

### 4. **Report Plan Generation**
- **Location**: `agent.py`, `generate_report_plan()` function
- **Issue**: Multiple sequential LLM calls:
  - Initial query generation
  - Primary report generation (baseline)
  - Section generation
- **Impact**: Can take 30-60 seconds total
- **Recommendation**: Consider if the primary report generation step is necessary

## Timing Instrumentation Added

The following timing logs have been added to help identify bottlenecks:

### Report Plan Generation
- Query generation time
- Web search time
- Section generation time
- Total report plan generation time

### Section Processing
- Query generation time per section
- Web search time per section
- URL processing time (total and per-URL for slow URLs >5s)
- Section writing time
- Section grading time
- Total section processing time

### Final Sections
- Final section writing time

### Overall
- Total graph execution time displayed at completion

## How to Use

1. **Run a report generation** and watch the console output
2. **Look for timing logs** with the ⏱️ emoji
3. **Identify slow operations**:
   - URLs taking >5 seconds will be logged individually
   - Section processing times are logged
   - Total times are shown at completion

## Example Output

You'll now see logs like:
```
   ⏱️  Query generation took 3.45s
   ⏱️  Found 15 sources (search took 4.23s)
   ⏱️  Section generation took 12.56s
   ⏱️  Total report plan generation: 20.24s
   
   ⏱️  Query generation took 2.10s
   ⏱️  Retrieved 8 sources (took 3.45s)
   ⏱️  Processed 8 URLs in 45.23s (avg: 5.65s/URL)
         ⚠️  URL 3/8 took 12.34s
   ⏱️  Section writing took 15.67s
   ⏱️  Section grading took 8.90s
   ✅ Section 'Mechanism of Action' completed (Total time: 70.23s)
   
   ✅ RESEARCH COMPLETE!
   • Total time: 5m 23s (323.45s)
```

## Next Steps for Optimization

1. **Parallelize URL Processing**: Convert the sequential URL loop to async parallel processing
2. **Cache Embedding Model**: The embedding model is already cached globally (good!)
3. **Optimize LLM Calls**: Review if all LLM calls are necessary, consider reducing token counts
4. **Add Request Timeouts**: Add timeouts to URL extraction to prevent hanging on slow URLs
5. **Consider Batching**: Batch multiple operations where possible

## Files Modified

- `agent.py`: Added timing instrumentation to all major functions
- `main.py`: Added overall timing tracking for graph execution
