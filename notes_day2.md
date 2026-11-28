Temperature 0 gave near-identical output, but not perfectly identical.
Temperature 1.0 gave more varied wording and sometimes ignored the format.
A system prompt changed tone and length but didn't make the facts correct (the Big Four mistake).
finish_reason=length can mean no output at all with a reasoning model.
Budget max_tokens for reasoning plus the answer.
Streaming sends the answer in small pieces over an open connection, so create() returns before generation finishes and your loop receives text as it's produced. Total time stays the same, but the first text appears sooner, and some chunks carry no text, so check for content before printing.