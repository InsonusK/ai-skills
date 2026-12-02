using Ardalis.Specification;
using Microsoft.EntityFrameworkCore;
using TodoExampleService.Infrastructure.Database.Postgres;
using TodoExampleService.Infrastructure.Database.Postgres.Repositories;
using TodoExampleService.Infrastructure.Database.Postgres.Testing;
using TodoExampleService.Modules.Todo.Domain.Entities;
using TodoExampleService.Shared.Errors;
using Xunit;

namespace TodoExampleService.Infrastructure.Database.Postgres.Tests;

public sealed class LoadedDataTests
{
    private sealed class AllItems : Specification<Item>, ISingleResultSpecification<Item> { }
    private sealed class Projected : Specification<Item, Item>, ISingleResultSpecification<Item, Item>
    {
        public Projected() { Query.Select(item => item); }
    }

    [Theory]
    [InlineData("   ")]
    [InlineData("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")]
    public async Task RejectedStoredTitleIsServiceFailure(string title)
    {
        await using var database = await TestDatabase.CreateAsync();
        await using var context = new AppDbContext(new DbContextOptionsBuilder<AppDbContext>().UseNpgsql(database.Dsn).Options);
        await context.Database.EnsureCreatedAsync();
        await context.Database.ExecuteSqlInterpolatedAsync($"INSERT INTO list_items(list_id,title,done) VALUES ({"corrupt-list"},{title},false)");
        var repository = new PostgresRepository<Item>(context);
        var spec = new AllItems();
        var projected = new Projected();
        var readers = new Func<Task>[] {
            async () => { await repository.ListAsync(); },
            async () => { await repository.ListAsync(spec); },
            async () => { await repository.ListAsync(projected); },
            async () => { await repository.FirstOrDefaultAsync(spec); },
            async () => { await repository.FirstOrDefaultAsync(projected); },
            async () => { await repository.SingleOrDefaultAsync(spec); },
            async () => { await repository.SingleOrDefaultAsync(projected); },
            async () => { await repository.GetByIdAsync(1L); },
            async () => { await foreach (var _ in repository.AsAsyncEnumerable(spec)) { } }
        };
        foreach (var read in readers)
        {
            var error = await Assert.ThrowsAsync<InvalidOperationException>(read);
            Assert.Null(ErrorKindException.KindOf(error));
            Assert.Null(error.InnerException);
            Assert.Contains("stored Item reconstruction failed", error.Message);
            Assert.Empty(context.ChangeTracker.Entries());
        }
        var caller = Assert.Throws<ErrorKindException>(() => new Item(title));
        Assert.Equal(ErrorKind.Invalid, caller.Kind);
    }
    [Fact]
    public async Task StreamReadPreservesCancellation()
    {
        await using var database = await TestDatabase.CreateAsync();
        await using var context = new AppDbContext(new DbContextOptionsBuilder<AppDbContext>().UseNpgsql(database.Dsn).Options);
        await context.Database.EnsureCreatedAsync();
        var repository = new PostgresRepository<Item>(context);
        await repository.AddAsync(new Item("valid"));
        context.ChangeTracker.Clear();
        using var cancellation = new CancellationTokenSource();
        cancellation.Cancel();
        await Assert.ThrowsAnyAsync<OperationCanceledException>(async () =>
        {
            await foreach (var _ in repository.AsAsyncEnumerable(new AllItems()).WithCancellation(cancellation.Token)) { }
        });
    }

}
