using Xunit;
using Xunit.Abstractions;
using TodoExampleService.Client.Todo.Tests.Steps;

namespace TodoExampleService.Client.Todo.Tests;

public sealed class LoadedDataTests(ITestOutputHelper output)
{
    [Fact]
    public async Task InvalidUpstreamEntityIsServiceFailure()
    {
        await using var harness = new TodoApiSteps(output);
        await harness.AssertInvalidUpstreamEntityIsServiceFailure();
    }
}
