
# 整形

> [!note] 通过 `std::any::type_name` 可以辅助获取 rust类型。见 [[#A.1 整形例子|例子]]

类型定义:

| 类型                    | 说明                                              | 例子                                                                                                                   |
| --------------------- | ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| i8,i16,i32,i64,i128   | 带符号整型                                           | 1,-1,,0x1,-0x1, 0o1,<br><br>如果不指定整形类型，rust默认会识别为`i32`<br>但是数据不符合`i32`类型，则会编译报错。需要手动制定类型<br><br>代码例子见 [[#A.1 整形例子]]   |
| u8,u16,u32,u64,u128   | 不带符号类型                                          | `b'*'` 默认为`u8`类型, 因为整形会默认识别为i32, 所以其他整形立即数都需要手动指定类型，才能变成`uXX`.<br>e.g.<br>`let a = 1; //i32`<br>`let a:u8 = 1; //u8` |
| isize, usize          | 与机器字一样大的有符号和无符号整数, 类似于C语言中的 `int, unsigned int` | （和整形相同)<br><br>代码例子见 [[#A.2 usize,isize例子]]                                                                          |
| f32, f64              | 单精度浮点和双精度浮点                                     | 3.1415, 1.14f32, 6.12342e23f64                                                                                       |
| bool                  | 布尔值                                             | true,false                                                                                                           |
| char                  | Unicode字符, 32-bit                               | 'x', '\n','哈','\x6f','\u{KAO}' (待测试)                                                                                 |
| (char, u8, i32)<br>() | 元组，允许混合多种类型<br>单元（空元组)                          | (‘%', 0x7f,-1)<br>()                                                                                                 |
| struct xxx            |                                                 |                                                                                                                      |
| enum {}               | 枚举                                              |                                                                                                                      |
| Box`<Attend>`         | Box：指向堆中值的拥有型指针                                 | Box::new(xxx)                                                                                                        |
| &i32, &mut i32        | 共享引用，共享可变引用                                     |                                                                                                                      |
| String                | UTF-8 字符串，动态分配大小                                | 可以通过<br>`"aaa".to_string()`获取                                                                                        |
| &str                  | 对str的引用:指向UTF-8文本的非拥挤型指针                        | 我的理解是常量字符串                                                                                                           |
| Option<&str>          | 可选值                                             |                                                                                                                      |
| ....                  |                                                 |                                                                                                                      |

> [!note] `char` 既不是 `u8`, 也不是`u32`(和`C`不同)

**整形前缀后缀 "中缀"**:
* **前缀**: 可以在整形前面加 `0x`, `0o`, `0b` 表示十六进制，八进制和二进制
* **后缀**: 可以加一个后缀表示他们的类型，例如 `u8`, `i32`
* **“中缀”**: 未了让长数值更容易读，在数字之间插入下划线。例如 `4_212_11221_22`
例子
```rust
fn main()
{
	println!("{}", 0x100_00_);
	println!("{}", 0x_100_00_);
	println!("{}", 0x_1_0_0_0_0_i32);
}
```

**整形b'xxx'**
单个字符可以用 `b'xxx'` 转换为整形`u8`类型，例如 `b'A'` 其和`65u8`完全等效。

**整形转换**
可以用 `as` 运算符转换为另一种类型
```rust
fn main()
{
    assert_eq!(1000_u16 as u32, 1000_u32);
    assert_eq!(255_u16 as u8, 255_u8);
}
```

运算:
整形可以参与一些运算:
```rust
assert_eq!(2_u16.pow(4), 16);    //求幂
assert_eq!((-4_i32).abs(), 4);   //求绝对值
```

但是使用整形做一些运算，需要指定类型，下面编译会报错:
```rust
assert_eq!((-4).abs(), 4);   //求绝对值, 不指定类型
//报错信息
//error[E0689]: can't call method `abs` on ambiguous numeric type `{integer}`
```
下面这样写也行:
```rust
assert_eq!(i32::abs(-4), 4);   //求绝对值, 不指定类型
```

**panic**
**运算溢出**时，可能会产生panic.
```rust
let mut i = 1;
loop {
	i = i + 1;
}
```
此程序在macos上跑1.2s左右panic
```rust
let mut i = 1;
loop {
	i = i + 100;
}
```

此程序在macos跑`14ms` panic

(其他的先略 #TODO)
****
# Bool
# 浮点

# char
> [!note] Rust char 类型是32-bit 表示单个 Unicode字符

```rust
assert_eq!(size_of::<char>(), 4);
```

`std::char` 还有一些好用的方法.

# 元组

**使用元组作为返回值**

rust 代码常常会将多个返回值，用一个元组:
```rust
fn return_result()->(&'static str, i32)
{
    return ("aaa", 0);
}
fn main()
{
    let ret = return_result();
    println!("{} {}", ret.0, ret.1);
    let (return_str, ret_int) = return_result();
    println!("{} {}", return_str, ret_int)
}
```

**单元类型**
只有一个值`()`。不返回值的函数的返回类型为 `()`, 例如: `std::mem::swap`
```rust
fn swap<T>(x: &mut T, y: &mut T)->();
```
**单个元素的元组**, 例如:
```rust
let a = ("hello world", ) //类型为 (&str, ) 需要注意的是，必须有逗号
```
# 指针类型

## 引用

和C语言指针一样 `&x` 就相当于对`x` 的引用，而`r=&x; *r` 则表示了获取到`r`指向的值 `x`。

> [!important] 和C语言指针不同的是，rust的引用永远不会为NULL

rust 有两种引用形式:
* &T: 不可变共享引用
* & mut T: 可变独占引用。只要引用存在，就不能有对该值的其他任何类型的引用。

Rust 使用共享引用和可写引用 "二选一" 来强制执行:
* 单人写入
* 多个读取者
## BOX
在堆中分配值最简单的方式是使用`Box::new`

```
let b = Box::new((12, "eggs")); //在堆中申请一个元组
```

`b`超出作用域时，内存会被立即释放。

## 裸指针
裸指针类型 `*mut T` 和 `* const T`, 使用裸指针是不安全的。

# 数组，向量和切片

## 数组
编写数组值的方法有好几种，最简单的方法是在方括号内写入一连串的同类型的值:
```rust
let array = [1,2,3,4,5];
let array = ["hello world", "hello gold"];
```

还可以通过`let array = [1: 1000]`, 来获取包含同一个值的数组。（上面语句将获取1000个1的数组)

获取数组值的方法和C一样，变量加index, `assert_eq!(array[3], 4);`

数组也有一些方法:
```
let array = [3,2,4];
assert_eq!(array.len(), 3);
assert_eq!(array.sort(), [2,3,4]);
```
## 向量

向量`Vec<T>` 是一个可调整大小的 `T`类型元素的数组，在堆分配。

**向量生成**
```rust
let mut vec1 = vec![2,3,4,5];
assert_eq!(vec1.iter().product::<i32>(), 120);
```

**批量生成**
和数组一样, `vec`也支持，批量生成同一个值的多个成员的vec:
```rust
//生成100个0的vec
let vec2 = vec![0;100];
```

**从迭代器生成**
```rust
let v: Vec<i32> = (0..5).collect();
assert_eq!(v, [0, 1,2,3,4])
// let v = (0..5).collect(); //报下面错误 
// 
//    --> vec_create3.rs:3:6
//     |
//   3 |     let v = (0..5).collect();
//     |         ^          ------- type must be known at this point
//
```

> [!note] 使用迭代器时，一定要给丁类型。否则会编译报错

**通过`Vec::new()`申请，并向量元素添加**
```rust
let vec1 = Vec::new();
vec1 = push(2);
vec1 = push(3);

assert_eq!(vec1, vec![2,3]);
```

***

**通过push可以向向量中添加**

```rust
let mut vec1 = vec![2,3,4,5];
assert_eq!(vec1.iter().product::<i32>(), 120);

vec1.push(2);
vec1.push(3);
assert_eq!(vec1.iter().product::<i32>(), 720);
```

**向量切片方法**

```rust
let mut str_arr = vec!["aaa", "ccc", "ddd", "bbb"];
str_arr.reverse();
assert_eq!(str_arr, vec!["bbb", "ddd", "ccc", "aaa"]);
```

可以正常运行,  但是文中提到，此调用会隐式地从慈祥两种借用一个 `&mut[&str]` 切片, 并在其上面调用 reverse.

> [!bug] 我并没有看懂这句话，因为我这边编译运行通过了。

**`Vec<T>`实现细节**
* **应用场景** :Vec 是rust基本数据类型，它主要用在==动态修改列表==的场景。有许多方法可以构建向量，或者扩展现有向量。
* **底层实现: 内存构造**: `Vec<T>`在实现上，有三个值组成
	* 指向元素在堆中分配的缓冲区指针
	* 实际包含的数量
	* 最大容量
* **底层实现: 动态扩展** :  前面提到，`Vec<T>`在实现上需要考虑动态扩展，也就是不像数组一样，超过了数组的值，就会溢出异常。所以，当其Vec 成员的实际数量 > 最大容量时，其会在堆中重新申请一个更大容量的 `Vec`, 将老的数据copy过去

**Vec常用优化**: Vec常用的优化，就是尽量预知能用到的最大长度，并在创建时指定最大长度创建。(`Vec::with_capacity`), 例如:
```rust
//最大长度为4
let vec1 = vec![1,2,3,4];
let vec2 = Vec::with_capacity(2);
```

**Vec查看长度的方法**

前面提到Vec有实际使用长度，和最大容量长度。可以分别用:
* `Vec::len()`
* `Vec::capacity()` 
获取，例子如下:
```rust
	//书中写的有问题，必须指定类型;
	let mut vec1:Vec<i32> = Vec::with_capacity(2);
	assert_eq!(vec1.len(), 0);
	assert_eq!(vec1.capacity(), 2);

	vec1.push(1);
	vec1.push(2);

	assert_eq!(vec1.len(), 2);
	assert_eq!(vec1.capacity(), 2);

	vec1.push(3);
	assert_eq!(vec1.len(), 3);
	//文中提到，最后打印出的容量不能保证为4， 但是至少 >= 3
	assert_eq!(vec1.capacity(), 4);
```

**insert,remove, pop**
```rust
let mut vec1 = vec![1,2,3,4,5];
//在index 3 的位置插入 31, 也就是在 在index 2 的后面
vec1.insert(3, 31);
assert_eq!(vec1, [1,2,3,31,4,5]);

//移除index 2 的成员
vec1.remove(2);
assert_eq!(vec1, [1,2,31,4,5]);

//移除最后一个成员
vec1.pop();
assert_eq!(vec1, [1,2,31,4]);

assert_eq!(vec1.pop(), Some(4));
vec1.pop();
vec1.pop();
assert_eq!(vec1.pop(), Some(1));
assert_eq!(vec1.pop(), None);
```

> [!note] `pop()`方法会移除最后一个元素并将其返回。即从 `Vec<T>`中弹出一个值，这个值为 `Option<T>`.如果向量已经空了，则返回`None`

**遍历vec**
```rust
let args: Vec<String> = std::env::args().skip(1).collect();
println!("{:?}", args);

for one_arg in args {
	println!("{}", one_arg);
}
```
输出:
```
["1", "2", "3", "4"]
1
2
3
4
```

## 切片
切片是指获取数组/向量中的一个区域。

**切片有以下特点**
* 切片可以是任意长度，所以他不能直接存储在变量或者作为函数返回值
* 切片总是通过引用传递
* 切片的引用是一个**胖指针**, 包括指向第一个元素的指针，和元素的数量

按照下面例子:
```rust
let vec1 = vec![1,2,3,4];
let arr1 = [1,2,3,4];

let sv = &vec1;
let sa = &arr1;
```

![[切片例子.excalidraw|切片例子图示]]

图中, 展示了切片数组和向量的不同

| type | 是否是胖指针        | 胖指针指向                                                 | 胖指针内容                    |
| ---- | ------------- | ----------------------------------------------------- | ------------------------ |
| 切片   | Y             | 如果是数组切片，指向<br>栈数组的第一个成员；<br>如果是向量切片：指向<br>堆向量数组的第一个成员 | 指针<br>切片长度               |
| 向量   | Y             | 指向堆向量数组的第一个成员                                         | 指针<br>当前向量成员数量<br>向量最大容量 |
| 数组   | N(可位于堆，也可位于栈) | N/A                                                   | N/A                      |
> [!note] 切片常用于将数组/向量，传递给子函数， 例如 `sort, reverse`方法

另外，切片可以引用数组和向量的一部分:
```rust
let v = vec![1,2,3,4];
//[a, b)
//第1个元素到第3个元素
assert_eq!(&v[0..3], &vec![1,2,3]);
//[a, ∞)
assert_eq!(&v[2..], &vec![3,4]);
//(-∞, b)
assert_eq!(&v[..3], &vec![1,2,3]);
```

> [!note] 也就是前必后开。

切片也会检查，切片的范围是否在 数组/向量之内:

```rust
let v = vec![1,2,3,4];
//panic
let _ = &v[0..5];
```

# 字符串类型

C++ 语言中使用:
* `const char *` 提供字符串字面量的指针类型(用于常量字符串)
* 标准库提供了`std::string` class. 在运行期间动态创建字符串
## 字符串字面量

**格式**: 
* 字符串字面量要用双引号引起来。`let str = "Hello world \"(written at least 1000 times)\""`
* 字符串在代码块中跨行，[[#A.3 字符串字面量代码跨行|例子]], 例子的输出说明: 如果不在当前行字符串末尾加 `\` 字符，则打印这两行中的所有字符，包括，前导空格，换行，制表符等等。而如果加了`\` 字符，则丢弃其后的换行符和前导空格。
* 反斜杠字符避免在加转义字符（反斜杠), `r"xxxx"`, e.g:
```rust
assert_eq!(r"\", "\\");
```

> [!note] 这个简直是太好用了，在C语言中就必须使用 `\\` 用两个反斜杠表示一个反斜杠, 尤其是使用正则表达式时。

* 关于双引号转义
在原始字符串中，不能使用反斜杠转义`"`, 因为在原始字符串中，不识别 `\` 转义 字符，需要在原始字符串开始和末尾，增加`###`, 如下
```rust
println!(r###"\"""""###);
```
打印: `\""""`

## 字符串

**带`b`前缀的字符串字面量都<mark style="background:#ff4d4f">不是</mark>==字符串==**, 这样的字符串都是`u8` 的切片，而不是Unicode文本:
```rust
let string = b"GET2";
assert_eq!(string, &[b'G', b'E', b'T', b'2']);
```

> [!note] 如果使用的 编辑器能显示string类型，则打印: 
> ```
> let string: &[u8; 4] = b"GET2";
> ```
> 表示是`u8`数组的切片引用, 其并不是字符串。不能用上面讨论过的任何字符串的方法。

字符串可以使用前面展示过的所有其他字面字符串的语法:
* 可以跨越多行，可以使用转义序列. 可以用反斜杠来连接行。不过原始字符串要以`br`开头
* 不能包含任何unicode 字符，如果要用，只能使用 `\xHH` 转义序列。
## 内存中的字符串?

Rust 字符串是 `Unicode` 字符序列，他们并不是以char数组形式存储到堆中，而是使用了`UTF-8`的格式:
* ASCII 字符 存储在单字节
* 其他字符占用多字节

```rust
let noodles = "noodles".to_string();
let oodles = &noodles[1..];
let poodles = "ಠ_ಠ";
```

![[rust程序设计.pdf#page=91&rect=40,326,561,635&width=500|rust程序设计, p.91]]  

* String 有一个可以调整大小的缓冲区，在堆上分配，可以将String抽象理解为. `Vec<u8>`
* 而 `&str` 本身就是对其他字符串的借用。类似于切片， 是一个胖指针, 包含实际的buffer地址和长度。可以将`&str`理解为 `&[u8]`

另外，字符串字面量通常分配在 只读段（和代码段一样），可以由 `&str`借用。

`String`/`&str` 的`.len()`方法会返回其长度。这个长度以==🟢字节==而不是以==字符==为单位。

```rust
assert_eq!("ಠ_ಠ".len(), 7);
assert_eq!("ಠ_ಠ".chars().count(), 3);
```

另外， 不能借用 `&str` 修改字符串字面量:

```rust
let mut s = "hello";
s[0] = 'H'; //错误，因为无法修改 &str
s.push('\n'); //错误 没有push()方法
```

所以要在运行期新创建字符串，可以使用`String` ， 类似:
```rust
fn main()
{
	let mut s = "hello".to_string();
	//let mut s_tmp = "hello";
	s.replace_range(0..1, "H");
	//s_tmp.replace_range(0..1, "H"); //错误
	s.push('\n');
	//s_tmp.push('\n');               //错误
	assert_eq!(s, "Hello\n".to_string());
}
```


## String

`&str`很像 `&[T]`(切片借用)。而 `String` 则类似于 `Vec<T>`, 对比两者:

![[rust程序设计.pdf#page=92&rect=34,314,551,510&width=600| rust程序设计, p.92]]
表中，可以发现 `Vec<T> -- String` && `&[T] -- &str`  之间的联系。主要是在借用方面(自动转换)

**创建String的方法**
* `.to_string()`
* `.to_owned` ==🔴后面介绍 ==
* `.format!()` 该宏的工作方式和 `println!()`类似，只不过它不是打印，而是返回一个`String`, 并且不会添加换行符
```rust
assert_eq!(format!("{}{}",1,2), "12".to_string());
```
* 字符串数组，切片，向量的 `.concat()`, `.join(sep)`
```rust
fn main()
{
	let bits = vec!["1", "2", "3"];
	assert_eq!(bits.concat(), "123");
	assert_eq!(bits.join(","), "1,2,3");
	assert_eq!(bits.join(","), "1,2,3");
	let bits = ["1", "2", "3"];
	assert_eq!(bits.join(","), "1,2,3");
	
	let _bits = &bits[0..2];
	assert_eq!(_bits.join(","), "1,2");
}
```

##  使用字符串

* 运算符: == && !=
```rust
assert!("ONE".to_lowercase() == "one");
```
* 运算符: $<$, $<=$, $>$, $>=$
* 还有一些其他方法 :
	* contains()
	* replace()
	* start_with()

# 附录
## A.1 整形例子
```rust
use std::any::type_name;

fn type_of<T>(_: &T) -> &'static str {
    type_name::<T>()
}

fn main() {
    let mut a = Vec::new();
    a.push(1);
    a.push(-1);
    a.push(0x1);
    a.push(-0x1);
    a.push(0o1);
    a.push(-0o1);
    //打开这个会编译报错
    //a.push(b'x');

    for x in &a {
    	println!("value: {} type: {}", x, type_of(x));
    }
    let b = b'x';
    println!("value { } type {}", b, type_of(&b));
    //使用下面的话会报错
    //let c = 0x10000000000;
    let c:i64 = 0x10000000000;
    println!("value { } type {}", c, type_of(&c));
    let d:u8 = 0x1;
    println!("value { } type {}", d, type_of(&d));
}
```

输出:
```
value: 1 type: i32
value: -1 type: i32
value: 1 type: i32
value: -1 type: i32
value: 1 type: i32
value: -1 type: i32
value 120 type u8
value 1099511627776 type i64
value 1 type u8
```

也就是说，`b'x'` 的类型是u8

## A.2 usize,isize例子
```rust
use std::mem::size_of;
fn get_size_of<T> (_: &T) -> usize {
	size_of::<T>()
}

fn main()
{
	let a:isize = 1;
	let b:usize = 2;
	println!("isize type len {}\n", get_size_of(&a));
	println!("usize type len {}\n", get_size_of(&b));
	//这样写也行
	//println!("usize type len {}\n", size_of::<usize>, size_of::<isize>);
}
```

输出:
```
isize type len 8
usize type len 8
```

## A.3 字符串字面量代码跨行


```rust
   let str = "Hello world
        \"written at least 1000 times\"";

    println!("{} {}", "1.", str);

    let str = "Hello world
\"written at least 1000 times\"";

    println!("{} {}", "2.", str);

    let str = "Hello world \
        \"written at least 1000 times\"";
    println!("{} {}", "3.", str);
```

输出:
```
1. Hello world
        "written at least 1000 times"
2. Hello world
"written at least 1000 times"
3. Hello world "written at least 1000 times"
```

## B.1 rust常用语

| -   | 解释                                                                                                                             |
| --- | ------------------------------------------------------------------------------------------------------------------------------ |
| 字面量 | 表示是直接在代码中写出来的值 e.g.<br>let a = 1;<br>let b = "aaaa";<br>let c = [1,2,3,4];<br>let d = Vec::new();<br>其中，a, b, c都是字面量赋值的; 而d不是。 |
|     |                                                                                                                                |