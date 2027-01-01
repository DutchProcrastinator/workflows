-- Synthetic fixture for the self-test of lua-test.yml.
assert(jit, 'not running on LuaJIT')
assert(1 + 1 == 2)
print('ok')
