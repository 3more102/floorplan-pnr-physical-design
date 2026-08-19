module cdc_pulse_sync (
    input  logic src_clk,
    input  logic src_rst_n,
    input  logic src_pulse,
    input  logic dst_clk,
    input  logic dst_rst_n,
    output logic dst_pulse
);
    logic src_toggle;
    logic dst_sync1, dst_sync2, dst_sync2_d;

    always_ff @(posedge src_clk or negedge src_rst_n) begin
        if (!src_rst_n)
            src_toggle <= 1'b0;
        else if (src_pulse)
            src_toggle <= ~src_toggle;
    end

    always_ff @(posedge dst_clk or negedge dst_rst_n) begin
        if (!dst_rst_n) begin
            dst_sync1   <= 1'b0;
            dst_sync2   <= 1'b0;
            dst_sync2_d <= 1'b0;
        end else begin
            dst_sync1   <= src_toggle;
            dst_sync2   <= dst_sync1;
            dst_sync2_d <= dst_sync2;
        end
    end

    assign dst_pulse = dst_sync2 ^ dst_sync2_d;
endmodule
