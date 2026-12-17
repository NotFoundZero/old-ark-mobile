.text
.global hook_player_tick
hook_player_tick:
sub sp, sp, #688
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
stp x4, x5, [sp, #32]
stp x6, x7, [sp, #48]
stp x8, x9, [sp, #64]
stp x10, x11, [sp, #80]
stp x12, x13, [sp, #96]
stp x14, x15, [sp, #112]
stp x16, x17, [sp, #128]
stp x18, x30, [sp, #144]
stp q0, q1, [sp, #160]
stp q2, q3, [sp, #192]
stp q4, q5, [sp, #224]
stp q6, q7, [sp, #256]
stp q8, q9, [sp, #288]
stp q10, q11, [sp, #320]
stp q12, q13, [sp, #352]
stp q14, q15, [sp, #384]
stp q16, q17, [sp, #416]
stp q18, q19, [sp, #448]
stp q20, q21, [sp, #480]
stp q22, q23, [sp, #512]
stp q24, q25, [sp, #544]
stp q26, q27, [sp, #576]
stp q28, q29, [sp, #608]
stp q30, q31, [sp, #640]
mrs x8, nzcv
str x8, [sp, #672]
adr x0, hook_player_tick
mov x9, #:abs_g0_nc:hook_player_tick
movk x9, #:abs_g1_nc:hook_player_tick
movk x9, #:abs_g2_nc:hook_player_tick
sub x0, x0, x9
mov x1, #1
mov x2, sp
mov x3, x19
bl trace_dispatch
ldr x8, [sp, #672]
msr nzcv, x8
ldp q0, q1, [sp, #160]
ldp q2, q3, [sp, #192]
ldp q4, q5, [sp, #224]
ldp q6, q7, [sp, #256]
ldp q8, q9, [sp, #288]
ldp q10, q11, [sp, #320]
ldp q12, q13, [sp, #352]
ldp q14, q15, [sp, #384]
ldp q16, q17, [sp, #416]
ldp q18, q19, [sp, #448]
ldp q20, q21, [sp, #480]
ldp q22, q23, [sp, #512]
ldp q24, q25, [sp, #544]
ldp q26, q27, [sp, #576]
ldp q28, q29, [sp, #608]
ldp q30, q31, [sp, #640]
ldp x18, x30, [sp, #144]
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [sp, #32]
ldp x6, x7, [sp, #48]
ldp x8, x9, [sp, #64]
ldp x10, x11, [sp, #80]
ldp x12, x13, [sp, #96]
ldp x14, x15, [sp, #112]
ldp x16, x17, [sp, #128]
add sp, sp, #688
ldr x0, [x19, #0x1070]
.set return_player_tick, 0x2bfe3cc
b return_player_tick
.global hook_set_inventory
hook_set_inventory:
sub sp, sp, #688
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
stp x4, x5, [sp, #32]
stp x6, x7, [sp, #48]
stp x8, x9, [sp, #64]
stp x10, x11, [sp, #80]
stp x12, x13, [sp, #96]
stp x14, x15, [sp, #112]
stp x16, x17, [sp, #128]
stp x18, x30, [sp, #144]
stp q0, q1, [sp, #160]
stp q2, q3, [sp, #192]
stp q4, q5, [sp, #224]
stp q6, q7, [sp, #256]
stp q8, q9, [sp, #288]
stp q10, q11, [sp, #320]
stp q12, q13, [sp, #352]
stp q14, q15, [sp, #384]
stp q16, q17, [sp, #416]
stp q18, q19, [sp, #448]
stp q20, q21, [sp, #480]
stp q22, q23, [sp, #512]
stp q24, q25, [sp, #544]
stp q26, q27, [sp, #576]
stp q28, q29, [sp, #608]
stp q30, q31, [sp, #640]
mrs x8, nzcv
str x8, [sp, #672]
adr x0, hook_set_inventory
mov x9, #:abs_g0_nc:hook_set_inventory
movk x9, #:abs_g1_nc:hook_set_inventory
movk x9, #:abs_g2_nc:hook_set_inventory
sub x0, x0, x9
mov x1, #2
mov x2, sp
mov x3, x19
bl trace_dispatch
ldr x8, [sp, #672]
msr nzcv, x8
ldp q0, q1, [sp, #160]
ldp q2, q3, [sp, #192]
ldp q4, q5, [sp, #224]
ldp q6, q7, [sp, #256]
ldp q8, q9, [sp, #288]
ldp q10, q11, [sp, #320]
ldp q12, q13, [sp, #352]
ldp q14, q15, [sp, #384]
ldp q16, q17, [sp, #416]
ldp q18, q19, [sp, #448]
ldp q20, q21, [sp, #480]
ldp q22, q23, [sp, #512]
ldp q24, q25, [sp, #544]
ldp q26, q27, [sp, #576]
ldp q28, q29, [sp, #608]
ldp q30, q31, [sp, #640]
ldp x18, x30, [sp, #144]
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [sp, #32]
ldp x6, x7, [sp, #48]
ldp x8, x9, [sp, #64]
ldp x10, x11, [sp, #80]
ldp x12, x13, [sp, #96]
ldp x14, x15, [sp, #112]
ldp x16, x17, [sp, #128]
add sp, sp, #688
str x1, [x0, #0x1070]
.set return_set_inventory, 0x29aa9a8
b return_set_inventory
.global hook_inventory_ctor
hook_inventory_ctor:
sub sp, sp, #688
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
stp x4, x5, [sp, #32]
stp x6, x7, [sp, #48]
stp x8, x9, [sp, #64]
stp x10, x11, [sp, #80]
stp x12, x13, [sp, #96]
stp x14, x15, [sp, #112]
stp x16, x17, [sp, #128]
stp x18, x30, [sp, #144]
stp q0, q1, [sp, #160]
stp q2, q3, [sp, #192]
stp q4, q5, [sp, #224]
stp q6, q7, [sp, #256]
stp q8, q9, [sp, #288]
stp q10, q11, [sp, #320]
stp q12, q13, [sp, #352]
stp q14, q15, [sp, #384]
stp q16, q17, [sp, #416]
stp q18, q19, [sp, #448]
stp q20, q21, [sp, #480]
stp q22, q23, [sp, #512]
stp q24, q25, [sp, #544]
stp q26, q27, [sp, #576]
stp q28, q29, [sp, #608]
stp q30, q31, [sp, #640]
mrs x8, nzcv
str x8, [sp, #672]
adr x0, hook_inventory_ctor
mov x9, #:abs_g0_nc:hook_inventory_ctor
movk x9, #:abs_g1_nc:hook_inventory_ctor
movk x9, #:abs_g2_nc:hook_inventory_ctor
sub x0, x0, x9
mov x1, #3
mov x2, sp
mov x3, x19
bl trace_dispatch
ldr x8, [sp, #672]
msr nzcv, x8
ldp q0, q1, [sp, #160]
ldp q2, q3, [sp, #192]
ldp q4, q5, [sp, #224]
ldp q6, q7, [sp, #256]
ldp q8, q9, [sp, #288]
ldp q10, q11, [sp, #320]
ldp q12, q13, [sp, #352]
ldp q14, q15, [sp, #384]
ldp q16, q17, [sp, #416]
ldp q18, q19, [sp, #448]
ldp q20, q21, [sp, #480]
ldp q22, q23, [sp, #512]
ldp q24, q25, [sp, #544]
ldp q26, q27, [sp, #576]
ldp q28, q29, [sp, #608]
ldp q30, q31, [sp, #640]
ldp x18, x30, [sp, #144]
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [sp, #32]
ldp x6, x7, [sp, #48]
ldp x8, x9, [sp, #64]
ldp x10, x11, [sp, #80]
ldp x12, x13, [sp, #96]
ldp x14, x15, [sp, #112]
ldp x16, x17, [sp, #128]
add sp, sp, #688
sub sp, sp, #0x40
.set return_inventory_ctor, 0x2a487c8
b return_inventory_ctor
.global hook_inventory_load
hook_inventory_load:
sub sp, sp, #688
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
stp x4, x5, [sp, #32]
stp x6, x7, [sp, #48]
stp x8, x9, [sp, #64]
stp x10, x11, [sp, #80]
stp x12, x13, [sp, #96]
stp x14, x15, [sp, #112]
stp x16, x17, [sp, #128]
stp x18, x30, [sp, #144]
stp q0, q1, [sp, #160]
stp q2, q3, [sp, #192]
stp q4, q5, [sp, #224]
stp q6, q7, [sp, #256]
stp q8, q9, [sp, #288]
stp q10, q11, [sp, #320]
stp q12, q13, [sp, #352]
stp q14, q15, [sp, #384]
stp q16, q17, [sp, #416]
stp q18, q19, [sp, #448]
stp q20, q21, [sp, #480]
stp q22, q23, [sp, #512]
stp q24, q25, [sp, #544]
stp q26, q27, [sp, #576]
stp q28, q29, [sp, #608]
stp q30, q31, [sp, #640]
mrs x8, nzcv
str x8, [sp, #672]
adr x0, hook_inventory_load
mov x9, #:abs_g0_nc:hook_inventory_load
movk x9, #:abs_g1_nc:hook_inventory_load
movk x9, #:abs_g2_nc:hook_inventory_load
sub x0, x0, x9
mov x1, #4
mov x2, sp
mov x3, x19
bl trace_dispatch
ldr x8, [sp, #672]
msr nzcv, x8
ldp q0, q1, [sp, #160]
ldp q2, q3, [sp, #192]
ldp q4, q5, [sp, #224]
ldp q6, q7, [sp, #256]
ldp q8, q9, [sp, #288]
ldp q10, q11, [sp, #320]
ldp q12, q13, [sp, #352]
ldp q14, q15, [sp, #384]
ldp q16, q17, [sp, #416]
ldp q18, q19, [sp, #448]
ldp q20, q21, [sp, #480]
ldp q22, q23, [sp, #512]
ldp q24, q25, [sp, #544]
ldp q26, q27, [sp, #576]
ldp q28, q29, [sp, #608]
ldp q30, q31, [sp, #640]
ldp x18, x30, [sp, #144]
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [sp, #32]
ldp x6, x7, [sp, #48]
ldp x8, x9, [sp, #64]
ldp x10, x11, [sp, #80]
ldp x12, x13, [sp, #96]
ldp x14, x15, [sp, #112]
ldp x16, x17, [sp, #128]
add sp, sp, #688
.set return_inventory_load, 0x768094c
b return_inventory_load
.global hook_inventory_destroy
hook_inventory_destroy:
sub sp, sp, #688
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
stp x4, x5, [sp, #32]
stp x6, x7, [sp, #48]
stp x8, x9, [sp, #64]
stp x10, x11, [sp, #80]
stp x12, x13, [sp, #96]
stp x14, x15, [sp, #112]
stp x16, x17, [sp, #128]
stp x18, x30, [sp, #144]
stp q0, q1, [sp, #160]
stp q2, q3, [sp, #192]
stp q4, q5, [sp, #224]
stp q6, q7, [sp, #256]
stp q8, q9, [sp, #288]
stp q10, q11, [sp, #320]
stp q12, q13, [sp, #352]
stp q14, q15, [sp, #384]
stp q16, q17, [sp, #416]
stp q18, q19, [sp, #448]
stp q20, q21, [sp, #480]
stp q22, q23, [sp, #512]
stp q24, q25, [sp, #544]
stp q26, q27, [sp, #576]
stp q28, q29, [sp, #608]
stp q30, q31, [sp, #640]
mrs x8, nzcv
str x8, [sp, #672]
adr x0, hook_inventory_destroy
mov x9, #:abs_g0_nc:hook_inventory_destroy
movk x9, #:abs_g1_nc:hook_inventory_destroy
movk x9, #:abs_g2_nc:hook_inventory_destroy
sub x0, x0, x9
mov x1, #5
mov x2, sp
mov x3, x19
bl trace_dispatch
ldr x8, [sp, #672]
msr nzcv, x8
ldp q0, q1, [sp, #160]
ldp q2, q3, [sp, #192]
ldp q4, q5, [sp, #224]
ldp q6, q7, [sp, #256]
ldp q8, q9, [sp, #288]
ldp q10, q11, [sp, #320]
ldp q12, q13, [sp, #352]
ldp q14, q15, [sp, #384]
ldp q16, q17, [sp, #416]
ldp q18, q19, [sp, #448]
ldp q20, q21, [sp, #480]
ldp q22, q23, [sp, #512]
ldp q24, q25, [sp, #544]
ldp q26, q27, [sp, #576]
ldp q28, q29, [sp, #608]
ldp q30, q31, [sp, #640]
ldp x18, x30, [sp, #144]
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [sp, #32]
ldp x6, x7, [sp, #48]
ldp x8, x9, [sp, #64]
ldp x10, x11, [sp, #80]
ldp x12, x13, [sp, #96]
ldp x14, x15, [sp, #112]
ldp x16, x17, [sp, #128]
add sp, sp, #688
sub sp, sp, #0x70
.set return_inventory_destroy, 0x2a5581c
b return_inventory_destroy
.global hook_active_tick
hook_active_tick:
sub sp, sp, #688
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
stp x4, x5, [sp, #32]
stp x6, x7, [sp, #48]
stp x8, x9, [sp, #64]
stp x10, x11, [sp, #80]
stp x12, x13, [sp, #96]
stp x14, x15, [sp, #112]
stp x16, x17, [sp, #128]
stp x18, x30, [sp, #144]
stp q0, q1, [sp, #160]
stp q2, q3, [sp, #192]
stp q4, q5, [sp, #224]
stp q6, q7, [sp, #256]
stp q8, q9, [sp, #288]
stp q10, q11, [sp, #320]
stp q12, q13, [sp, #352]
stp q14, q15, [sp, #384]
stp q16, q17, [sp, #416]
stp q18, q19, [sp, #448]
stp q20, q21, [sp, #480]
stp q22, q23, [sp, #512]
stp q24, q25, [sp, #544]
stp q26, q27, [sp, #576]
stp q28, q29, [sp, #608]
stp q30, q31, [sp, #640]
mrs x8, nzcv
str x8, [sp, #672]
adr x0, hook_active_tick
mov x9, #:abs_g0_nc:hook_active_tick
movk x9, #:abs_g1_nc:hook_active_tick
movk x9, #:abs_g2_nc:hook_active_tick
sub x0, x0, x9
mov x1, #8
mov x2, sp
mov x3, x19
bl trace_dispatch
ldr x8, [sp, #672]
msr nzcv, x8
ldp q0, q1, [sp, #160]
ldp q2, q3, [sp, #192]
ldp q4, q5, [sp, #224]
ldp q6, q7, [sp, #256]
ldp q8, q9, [sp, #288]
ldp q10, q11, [sp, #320]
ldp q12, q13, [sp, #352]
ldp q14, q15, [sp, #384]
ldp q16, q17, [sp, #416]
ldp q18, q19, [sp, #448]
ldp q20, q21, [sp, #480]
ldp q22, q23, [sp, #512]
ldp q24, q25, [sp, #544]
ldp q26, q27, [sp, #576]
ldp q28, q29, [sp, #608]
ldp q30, q31, [sp, #640]
ldp x18, x30, [sp, #144]
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [sp, #32]
ldp x6, x7, [sp, #48]
ldp x8, x9, [sp, #64]
ldp x10, x11, [sp, #80]
ldp x12, x13, [sp, #96]
ldp x14, x15, [sp, #112]
ldp x16, x17, [sp, #128]
add sp, sp, #688
str x19, [sp, #-0x20]!
.set return_active_tick, 0x2a61b10
b return_active_tick
