`timescale 1ns/1ps
module pnr_demo_tb;
  localparam int W = 16;
  logic clk = 0;
  logic rst_n = 0;
  logic en = 0;
  logic [2:0] op = 0;
  logic [W-1:0] a = 0, b = 0;
  logic mem_we = 0;
  logic [4:0] mem_addr = 0;
  logic [W-1:0] mem_wdata = 0;
  logic [W-1:0] result, mem_rdata;
  logic valid;

  pnr_demo_top dut (.*);
  always #5 clk = ~clk;

  task automatic do_alu(input logic [2:0] t_op,
                        input logic [W-1:0] t_a,
                        input logic [W-1:0] t_b,
                        input logic [W-1:0] expected);
    begin
      @(negedge clk);
      op = t_op; a = t_a; b = t_b; en = 1'b1;
      @(negedge clk);
      en = 1'b0;
      if (!valid || result !== expected) begin
        $error("ALU mismatch op=%0d a=%0h b=%0h got=%0h expected=%0h valid=%0b",
               t_op, t_a, t_b, result, expected, valid);
        $fatal(1);
      end
    end
  endtask

  initial begin
    repeat (3) @(negedge clk);
    rst_n = 1;

    do_alu(3'd0, 16'd12, 16'd7, 16'd19);
    do_alu(3'd1, 16'd12, 16'd7, 16'd5);
    do_alu(3'd2, 16'hA55A, 16'h0FF0, 16'h0550);
    do_alu(3'd4, 16'hAAAA, 16'h00FF, 16'hAA55);

    @(negedge clk);
    mem_we = 1; mem_addr = 5'd3; mem_wdata = 16'hBEEF;
    @(negedge clk);
    mem_we = 0;
    #1;
    if (mem_rdata !== 16'hBEEF) begin
      $error("Memory mismatch got=%0h", mem_rdata);
      $fatal(1);
    end

    $display("PASS: pnr_demo_top functional smoke test");
    $finish;
  end
endmodule
