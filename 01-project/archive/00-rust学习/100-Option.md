# 数据类型定义
Option 再rust中的定义为:
```rust
pub enum Option<T> {
    /// No value.
    #[lang = "None"]
    #[stable(feature = "rust1", since = "1.0.0")]
    None,
    /// Some value of type `T`.
    #[lang = "Some"]
    #[stable(feature = "rust1", since = "1.0.0")]
    Some(#[stable(feature = "rust1", since = "1.0.0")] T),
}
```

可以简化为:
```rust
enum Option<T> {
	None,
	Some(T)
}
```

> [!summary] 其本质上定义了一个枚举类型，这个类型允许某个对象是一个空指针。类似于C中的 `struct *a = alloc(10)`, `a` 可能指向一个内存，也可能是NULL (内存不足)

> [!done] Option就是为了解决 rust 中空指针而引入的。

# 方法
## as_ref
```rust
#[inline]
#[rustc_const_stable(feature = "const_option_basics", since = "1.48.0")]
#[stable(feature = "rust1", since = "1.0.0")]
pub const fn as_ref(&self) -> Option<&T> {
    match *self {
        Some(ref x) => Some(x),
        None => None,
    }
}
```

`ref` 的具体作用见 [[#A.1 ref作用]]。

我们来逐行分析:

* 参数 `as_ref(&self)`:  中的借用关系为 对象 调用方法 的默认方式（第一个参数 `&Option<T>`) 。
* 返回值 `Option<&T>`, Option 有种类型值，一个是 `Some(x)` 另一个是None
* `match *self`:  注意用于对 `*self` 进行模式匹配
* `Some(ref x)`: 表示模式匹配到`Some()` 。而`ref x`,  则类似于`let ref x = 内部值`,  **是内部值的==借用==**
* `Some(ref x) => Some(x)` : 如果匹配到 `Some()`, 则最终返回 `Some(x)`, x 为内部值的借用。

是不是有点抽象，我们举一个简单的例子:

```rust
fn func1() -> Option<i32>
{
	let str_option : Option<String> = Some("hehe".to_string());
	let mut b_str_option : Option<&String> = str_option.as_ref();

	println!("func1: b_str_option {}", b_str_option?);
	println!("func1: str_option {}", str_option?);

	/* 如果打开注释，则编译报错，原因，前一行已经 str_option? 已经将String(内部值)的所有权, 
	 * 从Option中拿出来转移给 str
	 * 然后下一行println!() 又通过 b_str_option? 通过借用的方式访问内部值。
	 * 而rust 不允许在引用后面还要使用时，移动它所借用的值。
	 */
	//let str = str_option?;
	println!("func2 b_str option {}", b_str_option?);
	b_str_option = None;
	return None;
}

fn main()
{
	let _ = func();
	let _ = func2();
}
```


# 和其他语法互动
## Option && ?
如果对一个Option 类加 `?` 操作符。举例 :
```rust

fn test_func(call_index: u8, a: Option<i32>) -> Option<i32>
{
	let b = a?;
	println!("[{}] b is {}", call_index, b);
	
	return Some(b);
}
 
fn main()
{
	let _ = test_func(1, Some(1));
	let _ = test_func(2, Some(2));
	let result = test_func(3, None);
	assert_eq!(result, None);
}
```


结果输出:
```
[1] b is 1 
[2] b is 2
```

为什么`let result = test_func(3, None)` 没有打印, 
因为`let b = a?` 等价于:

```rust
let b = match opt {
    Some(v) => v,
    None => return None,
};
```
所以，还没有到 `println!()` 就直接返回 `None` 了