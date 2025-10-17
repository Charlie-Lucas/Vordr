/**
 * Example test suite
 *
 * This is a placeholder test file to demonstrate the testing structure.
 */

describe('Example Test Suite', () => {
  it('should pass a simple test', () => {
    expect(true).toBe(true);
  });

  it('should perform arithmetic correctly', () => {
    const result = 1 + 1;
    expect(result).toBe(2);
  });

  describe('Nested describe block', () => {
    it('should handle strings', () => {
      expect('hello').toBe('hello');
    });

    it('should handle arrays', () => {
      expect([1, 2, 3]).toEqual([1, 2, 3]);
    });
  });
});

describe('Example Class Tests', () => {
  let instance: any;

  beforeEach(() => {
    instance = { value: 42 };
  });

  afterEach(() => {
    instance = null;
  });

  it('should use beforeEach setup', () => {
    expect(instance.value).toBe(42);
  });

  it('should handle async operations', async () => {
    const promise = Promise.resolve('success');
    await expect(promise).resolves.toBe('success');
  });
});

describe('Parameterized Tests', () => {
  test.each([
    [1, 2],
    [2, 4],
    [3, 6],
  ])('should multiply %i by 2 to get %i', (input, expected) => {
    expect(input * 2).toBe(expected);
  });
});
