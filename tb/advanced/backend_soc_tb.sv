`timescale 1ns/1ps
module backend_soc_tb;
  logic clk = 0;
  logic rst_n = 0;
  logic job_valid = 0;
  logic [1:0] job_tile = 0;
  logic [2:0] job_op = 0;
  logic [31:0] job_a = 0, job_b = 0;
  logic [3:0] job_dst = 0;
  logic result_valid;
  logic [31:0] result;
  logic dma_start = 0;
  logic [7:0] dma_length = 0;
  logic dma_busy, dma_done;
  logic [31:0] dma_checksum;

  backend_soc_top dut (.*);
  always #5 clk = ~clk;

  initial begin
    repeat (4) @(negedge clk);
    rst_n = 1'b1;

    @(negedge clk);
    job_tile = 2'd0; job_op = 3'd0; job_a = 32'd10; job_b = 32'd7; job_dst = 4'd1; job_valid = 1'b1;
    @(negedge clk);
    job_valid = 1'b0;
    wait (result_valid === 1'b1);
    if (result !== 32'd17) begin
      $error("Unexpected tile result: %0d", result);
      $fatal(1);
    end

    @(negedge clk);
    dma_length = 8'd4; dma_start = 1'b1;
    @(negedge clk);
    dma_start = 1'b0;
    wait (dma_done === 1'b1);
    if (dma_busy !== 1'b0) begin
      $error("DMA still busy when done asserted");
      $fatal(1);
    end

    $display("PASS: backend_soc_top hierarchy smoke test");
    $finish;
  end
endmodule
