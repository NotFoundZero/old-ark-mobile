ENTRY(trace_dispatch)
SECTIONS { . = 0x7681000; .text : { KEEP(*(.text*)) *(.rodata*) } /DISCARD/ : { *(.comment*) *(.eh_frame*) *(.note*) } }